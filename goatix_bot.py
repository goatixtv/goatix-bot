# goatix_bot.py
# pip install python-telegram-bot==20.7

import os
from telegram import InlineKeyboardButton, InlineKeyboardMarkup, Update
from telegram.ext import ApplicationBuilder, CommandHandler, CallbackQueryHandler, ContextTypes

BOT_TOKEN = os.getenv("BOT_TOKEN", "TON_TOKEN_ICI")  # Mets ton token BotFather ici

SUPPORT_HANDLE = "@goatixtv_support"

# ---------------- TEXTES INSTALLATION ----------------
SAMSUNG_LG_TEXT = """
📺 Installation sur Smart TV Samsung / LG

1️⃣ Ouvrez le magasin d’applications de votre TV
2️⃣ Recherchez “IPTV Smarters Player”
3️⃣ Installez et lancez l’application
4️⃣ Dans Xtream Account → entrez vos identifiants envoyés par mail
"""

SAMSUNG_2019_TEXT = """
📺 Installation sur Samsung (modèles ≤ 2019)

1️⃣ Téléchargez ici : http://player.ps/ ou direct https://download.tvplayers.net/userwidget.zip
2️⃣ Décompressez et copiez le dossier “userwidget” sur clé USB
3️⃣ Branchez la clé dans la TV → installation auto
4️⃣ Dans Xtream Account → entrez vos identifiants envoyés par mail
"""

ANDROID_PHONE_TEXT = """
📱 Installation sur Android

1️⃣ Téléchargez ici : http://player.ps/ ou direct https://download.tvplayers.net/IPTVSmartersPlayer.apk
2️⃣ Installez et ouvrez
3️⃣ Acceptez le contrat
4️⃣ Dans XTREAM CODE → entrez :
   • Any name : profil
   • Username / Password : envoyés par mail
   • URL : http://line.premiumpowers.net
"""

IOS_TEXT = """
🍏 Installation sur iOS (iPhone / iPad)

1️⃣ Téléchargez l’app : https://apps.apple.com/us/app/smarters-player-lite/id1628995509
2️⃣ Installez et ouvrez
3️⃣ Dans XTREAM CODE → entrez vos identifiants envoyés par mail
"""

WINDOWS_TEXT = """
💻 Installation sur Windows

1️⃣ Téléchargez ici : http://player.ps/ ou direct https://download.tvplayers.net/IPTVSmartersPlayer3.5.4.exe
2️⃣ Installez et ouvrez
3️⃣ Dans Xtream Account → entrez vos identifiants envoyés par mail
"""

MAC_TEXT = """
💻 Installation sur Mac

1️⃣ Téléchargez l’app : https://apps.apple.com/us/app/smarters-player-lite/id1628995509
2️⃣ Installez et ouvrez
3️⃣ Dans XTREAM CODE → entrez vos identifiants envoyés par mail
"""

FIRESTICK_TEXT = """
🔥 Installation sur FireStick

1️⃣ Paramètres → Ma Fire TV → activer mode développeur et sources inconnues
2️⃣ Installez “Downloader”
3️⃣ Entrez le code 250931 (ou 922519)
4️⃣ Installez Smarters Player et configurez avec vos identifiants
"""

APPLE_TV_TEXT = """
🍏 Installation sur Apple TV

1️⃣ Téléchargez l’app : https://apps.apple.com/us/app/smarters-player-lite/id1628995509
2️⃣ Installez et ouvrez
3️⃣ Dans XTREAM CODE → entrez vos identifiants envoyés par mail
"""

# ---------------- TEXTES ABONNEMENTS ----------------
ABO_1M = "🎫 1 mois : 10€\n👉 Paiement : https://happywouafdogs.com/checkout/?add-to-cart=1719"
ABO_3M = "🎫 3 mois : 25€\n👉 Paiement : https://happywouafdogs.com/checkout/?add-to-cart=1745"
ABO_6M = "🎫 6 mois : 40€\n👉 Paiement : https://happywouafdogs.com/checkout/?add-to-cart=1718"
ABO_12M = "🎫 12 mois : 60€\n👉 Paiement : https://happywouafdogs.com/checkout/?add-to-cart=1717"
ABO_PAY = "💳 Moyens de paiement : CB, Apple Pay, Google Pay\n👉 Crypto via support : @goatixtv_support"

# ---------------- TEXTES FAQ ----------------
FAQ_ABO_1 = "👉 Pour souscrire : rends-toi sur goatix.tv ou dans 💳 Abonnements de ce bot.\nDès paiement validé, identifiants envoyés par email."
FAQ_ABO_2 = "🎁 Essai gratuit disponible (hors jours de Ligue des Champions).\n👉 Contacte : @goatixtv_support\n⚠️ Places limitées."
FAQ_ABO_3 = "Pas de renouvellement auto.\n👉 Repasse par goatix.tv pour racheter un abonnement.\nTu recevras de nouveaux identifiants."
FAQ_ABO_4 = "👉 Compte utilisable sur plusieurs appareils mais actif sur 1 seul à la fois.\nPour multi-simultané, contacte : @goatixtv_support"

FAQ_PAY_1 = "💳 Moyens de paiement : CB, Apple Pay, Google Pay\n👉 Pour crypto, contacte : @goatixtv_support"
FAQ_PAY_2 = "⏳ Paiement validé mais pas reçu ?\nAttends quelques minutes et vérifie tes spams.\n👉 Si rien après 15 min : support avec preuve de paiement."
FAQ_PAY_3 = "✅ Paiements sécurisés (HTTPS + cryptage bancaire).\n👉 Goatix n’a jamais accès à tes données bancaires."

FAQ_CONN_1 = "⚡ Impossible de te connecter ?\n- Vérifie Internet\n- Vérifie identifiants\n- Redémarre routeur/appareil\n👉 Si ça persiste, contacte : @goatixtv_support"
FAQ_CONN_2 = "⚠️ Erreur « URL invalide » → Vérifie bien : http://line.premiumpowers.net\n👉 Si ça continue, support."
FAQ_CONN_3 = "🔑 Vérifie majuscules/minuscules des identifiants (copier/coller conseillé).\n👉 Si ça continue, support."
FAQ_CONN_4 = "🌍 VPN pas nécessaire sauf si ton FAI bloque.\n👉 Dans ce cas, utilise un VPN fiable."

FAQ_APPS = "📱 Appli recommandée : Smarters Player.\nAlternatives : Tivimate, IBO Player, GSE, IPTVX, Flex IPTV.\n👉 Tutoriaux dans 📺 Installation.\n👉 Si souci, support."

FAQ_QUALITY_1 = "⏳ Chaînes lentes ?\n- Vérifie débit (min 15 Mb/s)\n- Utilise Wi-Fi 5GHz ou câble\n👉 Sinon support"
FAQ_QUALITY_2 = "❄️ Image freeze ?\n- Vérifie Internet\n- Redémarre box/appareil\n👉 Sinon support"
FAQ_QUALITY_3 = "🔊 Son sans image ?\n- Mets à jour appli\n- Change d’appli IPTV\n👉 Sinon support"
FAQ_QUALITY_4 = "🎬 Films/séries ne se lancent pas ?\n- Vide cache\n- Essaie une autre appli\n👉 Sinon support"
FAQ_QUALITY_5 = "📡 Décalage live : normal (30s-1min)\n👉 Pour réduire : connexion rapide + change de flux."

FAQ_COMPAT = "🌍 Appareils compatibles : Smart TV, Android TV, Fire Stick, Apple TV, Windows, Mac, smartphones & tablettes.\n👉 Fonctionne partout dans le monde avec Internet stable.\n👉 VPN utile seulement si FAI bloque."

FAQ_TECH_1 = "🛠 Panne générale ?\n- Vérifie Internet\n- Mets à jour ton appli\n- Consulte @goatixtv\n👉 Si rien, support."
FAQ_TECH_2 = "⚡ Coupures/lenteurs ?\n- Vérifie Internet\n- Mets à jour l’appli\n- Redémarre box/appareil\n- Utilise Wi-Fi 5GHz\n👉 Sinon support"
FAQ_TECH_3 = "🌍 FAI bloque l’accès ?\n👉 Utilise un VPN fiable\n👉 Sinon support"
FAQ_TECH_4 = "📶 Débit recommandé :\n- 15 Mb/s stable pour live\n- 25 Mb/s pour HD/4K\n👉 Connexion filaire conseillée"

# ---------------- MENUS ----------------
def main_menu():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("📺 Installation", callback_data="installation")],
        [InlineKeyboardButton("💳 Abonnements", callback_data="abonnements")],
        [InlineKeyboardButton("❓ FAQ", callback_data="faq")],
        [InlineKeyboardButton("🆓 Essai gratuit", callback_data="essai")],
        [InlineKeyboardButton("🛠 Support", callback_data="support")]
    ])

def installation_menu():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("📺 Smart TV", callback_data="smarttv")],
        [InlineKeyboardButton("📱 Android", callback_data="android")],
        [InlineKeyboardButton("🍏 iOS", callback_data="ios")],
        [InlineKeyboardButton("💻 Windows", callback_data="windows")],
        [InlineKeyboardButton("💻 Mac", callback_data="mac")],
        [InlineKeyboardButton("🌍 Autres appareils", callback_data="autres")],
        [InlineKeyboardButton("🏠 Accueil", callback_data="home")]
    ])

def smarttv_menu():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("Samsung / LG", callback_data="samsunglg")],
        [InlineKeyboardButton("Samsung ≤ 2019", callback_data="samsung2019")],
        [InlineKeyboardButton("⬅️ Retour", callback_data="installation")]
    ])

def autres_menu():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🔥 Fire Stick", callback_data="firestick")],
        [InlineKeyboardButton("🍏 Apple TV", callback_data="appletv")],
        [InlineKeyboardButton("⬅️ Retour", callback_data="installation")]
    ])

def abonnements_menu():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("1 mois – 10€", callback_data="abo1")],
        [InlineKeyboardButton("3 mois – 25€", callback_data="abo3")],
        [InlineKeyboardButton("6 mois – 40€", callback_data="abo6")],
        [InlineKeyboardButton("12 mois – 60€", callback_data="abo12")],
        [InlineKeyboardButton("💳 Moyens de paiement", callback_data="moyens")],
        [InlineKeyboardButton("🏠 Accueil", callback_data="home")]
    ])

def faq_menu():
    return InlineKeyboardMarkup([
        [InlineKeyboardButton("🔑 Abonnement & Compte", callback_data="faq_abo")],
        [InlineKeyboardButton("💳 Paiement", callback_data="faq_pay")],
        [InlineKeyboardButton("⚡ Connexion & Accès", callback_data="faq_conn")],
        [InlineKeyboardButton("📱 Applications", callback_data="faq_apps")],
        [InlineKeyboardButton("📺 Lecture & Qualité", callback_data="faq_quality")],
        [InlineKeyboardButton("🌍 Compatibilité", callback_data="faq_compat")],
        [InlineKeyboardButton("🛠 Problèmes techniques", callback_data="faq_tech")],
        [InlineKeyboardButton("🏠 Accueil", callback_data="home")]
    ])

def faq_submenu(cat):
    if cat == "faq_abo":
        return InlineKeyboardMarkup([
            [InlineKeyboardButton("Souscrire", callback_data="faq_abo1")],
            [InlineKeyboardButton("Essai gratuit", callback_data="faq_abo2")],
            [InlineKeyboardButton("Renouvellement", callback_data="faq_abo3")],
            [InlineKeyboardButton("Multi-appareils", callback_data="faq_abo4")],
            [InlineKeyboardButton("⬅️ Retour", callback_data="faq")]
        ])
    if cat == "faq_pay":
        return InlineKeyboardMarkup([
            [InlineKeyboardButton("Moyens de paiement", callback_data="faq_pay1")],
            [InlineKeyboardButton("Pas reçu identifiants", callback_data="faq_pay2")],
            [InlineKeyboardButton("Paiement sécurisé ?", callback_data="faq_pay3")],
            [InlineKeyboardButton("⬅️ Retour", callback_data="faq")]
        ])
    if cat == "faq_conn":
        return InlineKeyboardMarkup([
            [InlineKeyboardButton("Connexion impossible", callback_data="faq_conn1")],
            [InlineKeyboardButton("URL invalide", callback_data="faq_conn2")],
            [InlineKeyboardButton("Identifiants non valides", callback_data="faq_conn3")],
            [InlineKeyboardButton("VPN nécessaire ?", callback_data="faq_conn4")],
            [InlineKeyboardButton("⬅️ Retour", callback_data="faq")]
        ])
    if cat == "faq_apps":
        return InlineKeyboardMarkup([
            [InlineKeyboardButton("Applications recommandées", callback_data="faq_apps1")],
            [InlineKeyboardButton("⬅️ Retour", callback_data="faq")]
        ])
    if cat == "faq_quality":
        return InlineKeyboardMarkup([
            [InlineKeyboardButton("Chaînes lentes", callback_data="faq_quality1")],
            [InlineKeyboardButton("Image freeze", callback_data="faq_quality2")],
            [InlineKeyboardButton("Son sans image", callback_data="faq_quality3")],
            [InlineKeyboardButton("Films/séries bloqués", callback_data="faq_quality4")],
            [InlineKeyboardButton("Décalage live", callback_data="faq_quality5")],
            [InlineKeyboardButton("⬅️ Retour", callback_data="faq")]
        ])
    if cat == "faq_compat":
        return InlineKeyboardMarkup([
            [InlineKeyboardButton("Appareils compatibles", callback_data="faq_compat1")],
            [InlineKeyboardButton("⬅️ Retour", callback_data="faq")]
        ])
    if cat == "faq_tech":
        return InlineKeyboardMarkup([
            [InlineKeyboardButton("Panne générale", callback_data="faq_tech1")],
            [InlineKeyboardButton("Coupures/lenteurs", callback_data="faq_tech2")],
            [InlineKeyboardButton("FAI bloque", callback_data="faq_tech3")],
            [InlineKeyboardButton("Débit recommandé", callback_data="faq_tech4")],
            [InlineKeyboardButton("⬅️ Retour", callback_data="faq")]
        ])

# ---------------- HANDLERS ----------------
async def start(update: Update, context: ContextTypes.DEFAULT_TYPE):
    await update.message.reply_text("👋 Bienvenue sur Goatix TV Bot :", reply_markup=main_menu())

async def button(update: Update, context: ContextTypes.DEFAULT_TYPE):
    q = update.callback_query
    await q.answer()

    # Retour home
    if q.data == "home":
        await q.edit_message_text("🏠 Menu principal :", reply_markup=main_menu())

    # Installation
    elif q.data == "installation":
        await q.edit_message_text("👉 Choisis ton type d’appareil :", reply_markup=installation_menu())
    elif q.data == "smarttv":
        await q.edit_message_text("📺 Smart TV :", reply_markup=smarttv_menu())
    elif q.data == "samsunglg":
        await q.edit_message_text(SAMSUNG_LG_TEXT, reply_markup=smarttv_menu())
    elif q.data == "samsung2019":
        await q.edit_message_text(SAMSUNG_2019_TEXT, reply_markup=smarttv_menu())
    elif q.data == "android":
        await q.edit_message_text(ANDROID_PHONE_TEXT, reply_markup=installation_menu())
    elif q.data == "ios":
        await q.edit_message_text(IOS_TEXT, reply_markup=installation_menu())
    elif q.data == "windows":
        await q.edit_message_text(WINDOWS_TEXT, reply_markup=installation_menu())
    elif q.data == "mac":
        await q.edit_message_text(MAC_TEXT, reply_markup=installation_menu())
    elif q.data == "autres":
        await q.edit_message_text("🌍 Autres appareils :", reply_markup=autres_menu())
    elif q.data == "firestick":
        await q.edit_message_text(FIRESTICK_TEXT, reply_markup=autres_menu())
    elif q.data == "appletv":
        await q.edit_message_text(APPLE_TV_TEXT, reply_markup=autres_menu())

    # Abonnements
    elif q.data == "abonnements":
        await q.edit_message_text("💳 Choisis une formule :", reply_markup=abonnements_menu())
    elif q.data == "abo1":
        await q.edit_message_text(ABO_1M, reply_markup=abonnements_menu())
    elif q.data == "abo3":
        await q.edit_message_text(ABO_3M, reply_markup=abonnements_menu())
    elif q.data == "abo6":
        await q.edit_message_text(ABO_6M, reply_markup=abonnements_menu())
    elif q.data == "abo12":
        await q.edit_message_text(ABO_12M, reply_markup=abonnements_menu())
    elif q.data == "moyens":
        await q.edit_message_text(ABO_PAY, reply_markup=abonnements_menu())

    # FAQ
    elif q.data == "faq":
        await q.edit_message_text("❓ FAQ - choisis une catégorie :", reply_markup=faq_menu())

    # FAQ categories
    elif q.data.startswith("faq_"):
        if q.data in ["faq_abo", "faq_pay", "faq_conn", "faq_apps", "faq_quality", "faq_compat", "faq_tech"]:
            await q.edit_message_text("❓ Choisis une question :", reply_markup=faq_submenu(q.data))
        elif q.data == "faq_abo1":
            await q.edit_message_text(FAQ_ABO_1, reply_markup=faq_submenu("faq_abo"))
        elif q.data == "faq_abo2":
            await q.edit_message_text(FAQ_ABO_2, reply_markup=faq_submenu("faq_abo"))
        elif q.data == "faq_abo3":
            await q.edit_message_text(FAQ_ABO_3, reply_markup=faq_submenu("faq_abo"))
        elif q.data == "faq_abo4":
            await q.edit_message_text(FAQ_ABO_4, reply_markup=faq_submenu("faq_abo"))
        elif q.data == "faq_pay1":
            await q.edit_message_text(FAQ_PAY_1, reply_markup=faq_submenu("faq_pay"))
        elif q.data == "faq_pay2":
            await q.edit_message_text(FAQ_PAY_2, reply_markup=faq_submenu("faq_pay"))
        elif q.data == "faq_pay3":
            await q.edit_message_text(FAQ_PAY_3, reply_markup=faq_submenu("faq_pay"))
        elif q.data == "faq_conn1":
            await q.edit_message_text(FAQ_CONN_1, reply_markup=faq_submenu("faq_conn"))
        elif q.data == "faq_conn2":
            await q.edit_message_text(FAQ_CONN_2, reply_markup=faq_submenu("faq_conn"))
        elif q.data == "faq_conn3":
            await q.edit_message_text(FAQ_CONN_3, reply_markup=faq_submenu("faq_conn"))
        elif q.data == "faq_conn4":
            await q.edit_message_text(FAQ_CONN_4, reply_markup=faq_submenu("faq_conn"))
        elif q.data == "faq_apps1":
            await q.edit_message_text(FAQ_APPS, reply_markup=faq_submenu("faq_apps"))
        elif q.data == "faq_quality1":
            await q.edit_message_text(FAQ_QUALITY_1, reply_markup=faq_submenu("faq_quality"))
        elif q.data == "faq_quality2":
            await q.edit_message_text(FAQ_QUALITY_2, reply_markup=faq_submenu("faq_quality"))
        elif q.data == "faq_quality3":
            await q.edit_message_text(FAQ_QUALITY_3, reply_markup=faq_submenu("faq_quality"))
        elif q.data == "faq_quality4":
            await q.edit_message_text(FAQ_QUALITY_4, reply_markup=faq_submenu("faq_quality"))
        elif q.data == "faq_quality5":
            await q.edit_message_text(FAQ_QUALITY_5, reply_markup=faq_submenu("faq_quality"))
        elif q.data == "faq_compat1":
            await q.edit_message_text(FAQ_COMPAT, reply_markup=faq_submenu("faq_compat"))
        elif q.data == "faq_tech1":
            await q.edit_message_text(FAQ_TECH_1, reply_markup=faq_submenu("faq_tech"))
        elif q.data == "faq_tech2":
            await q.edit_message_text(FAQ_TECH_2, reply_markup=faq_submenu("faq_tech"))
        elif q.data == "faq_tech3":
            await q.edit_message_text(FAQ_TECH_3, reply_markup=faq_submenu("faq_tech"))
        elif q.data == "faq_tech4":
            await q.edit_message_text(FAQ_TECH_4, reply_markup=faq_submenu("faq_tech"))

    # Essai gratuit
    elif q.data == "essai":
        await q.edit_message_text("🎁 Essai gratuit (hors Ligue des Champions)\n👉 Contacte : @goatixtv_support\n⚠️ Places limitées.", reply_markup=main_menu())

    # Support
    elif q.data == "support":
        await q.edit_message_text(f"🛠 Besoin d’aide ? Contacte {SUPPORT_HANDLE}", reply_markup=main_menu())

# ---------------- MAIN ----------------
def main():
    app = ApplicationBuilder().token(BOT_TOKEN).build()
    app.add_handler(CommandHandler("start", start))
    app.add_handler(CallbackQueryHandler(button))
    app.run_polling()

if __name__ == "__main__":
    main()