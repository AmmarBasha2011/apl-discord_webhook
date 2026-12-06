"""مولّد تلقائياً — مكتبة discord_webhook لـ APL.

مكتبة discord_webhook للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية discord_webhook، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

DISCORD_WEBHOOK_FUNCS = {
    "ديسكورد_ويبهوك_اسينك_ويبهوك_اسينك_ديسكورد_ويبهوك": "discord_webhook.async_webhook.AsyncDiscordWebhook",
    "ديسكورد_ويبهوك_اسينك_ويبهوك_اسينك_ديسكورد_ويبهوك_ابي_بوست_ريكويست": "discord_webhook.async_webhook.AsyncDiscordWebhook.api_post_request",
    "ديسكورد_ويبهوك_اسينك_ويبهوك_اسينك_ديسكورد_ويبهوك_احذف": "discord_webhook.async_webhook.AsyncDiscordWebhook.delete",
    "ديسكورد_ويبهوك_اسينك_ويبهوك_اسينك_ديسكورد_ويبهوك_هاندل_معدل_حد": "discord_webhook.async_webhook.AsyncDiscordWebhook.handle_rate_limit",
    "ديسكورد_ويبهوك_اسينك_ويبهوك_اسينك_ديسكورد_ويبهوك_يديت": "discord_webhook.async_webhook.AsyncDiscordWebhook.edit",
    "ديسكورد_ويبهوك_اسينك_ويبهوك_اسينك_ديسكورد_ويبهوك_يكسيكوت": "discord_webhook.async_webhook.AsyncDiscordWebhook.execute",
    "ديسكورد_ويبهوك_كونستانتس_ميساج_أعلام": "discord_webhook.constants.MessageFlags",
    "ديسكورد_ويبهوك_ويبهوك_ديسكورد_ويبهوك": "discord_webhook.webhook.DiscordWebhook",
    "ديسكورد_ويبهوك_ويبهوك_ديسكورد_ويبهوك_أضف_ملف": "discord_webhook.webhook.DiscordWebhook.add_file",
    "ديسكورد_ويبهوك_ويبهوك_ديسكورد_ويبهوك_أضف_يمبيد": "discord_webhook.webhook.DiscordWebhook.add_embed",
    "ديسكورد_ويبهوك_ويبهوك_ديسكورد_ويبهوك_إنشاء_باتش": "discord_webhook.webhook.DiscordWebhook.create_batch",
    "ديسكورد_ويبهوك_ويبهوك_ديسكورد_ويبهوك_ابي_بوست_ريكويست": "discord_webhook.webhook.DiscordWebhook.api_post_request",
    "ديسكورد_ويبهوك_ويبهوك_ديسكورد_ويبهوك_احذف": "discord_webhook.webhook.DiscordWebhook.delete",
    "ديسكورد_ويبهوك_ويبهوك_ديسكورد_ويبهوك_احذف_فيليس": "discord_webhook.webhook.DiscordWebhook.remove_files",
    "ديسكورد_ويبهوك_ويبهوك_ديسكورد_ويبهوك_احذف_ملف": "discord_webhook.webhook.DiscordWebhook.remove_file",
    "ديسكورد_ويبهوك_ويبهوك_ديسكورد_ويبهوك_احذف_يمبيد": "discord_webhook.webhook.DiscordWebhook.remove_embed",
    "ديسكورد_ويبهوك_ويبهوك_ديسكورد_ويبهوك_احذف_يمبيدس": "discord_webhook.webhook.DiscordWebhook.remove_embeds",
    "ديسكورد_ويبهوك_ويبهوك_ديسكورد_ويبهوك_امسح_اتاتشمينتس": "discord_webhook.webhook.DiscordWebhook.clear_attachments",
    "ديسكورد_ويبهوك_ويبهوك_ديسكورد_ويبهوك_جلب_يمبيدس": "discord_webhook.webhook.DiscordWebhook.get_embeds",
    "ديسكورد_ويبهوك_ويبهوك_ديسكورد_ويبهوك_ضبط_أعلام": "discord_webhook.webhook.DiscordWebhook.set_flags",
    "ديسكورد_ويبهوك_ويبهوك_ديسكورد_ويبهوك_ضبط_بروكسيس": "discord_webhook.webhook.DiscordWebhook.set_proxies",
    "ديسكورد_ويبهوك_ويبهوك_ديسكورد_ويبهوك_ضبط_كونتينت": "discord_webhook.webhook.DiscordWebhook.set_content",
    "ديسكورد_ويبهوك_ويبهوك_ديسكورد_ويبهوك_هاندل_معدل_حد": "discord_webhook.webhook.DiscordWebhook.handle_rate_limit",
    "ديسكورد_ويبهوك_ويبهوك_ديسكورد_ويبهوك_يديت": "discord_webhook.webhook.DiscordWebhook.edit",
    "ديسكورد_ويبهوك_ويبهوك_ديسكورد_ويبهوك_يكسيكوت": "discord_webhook.webhook.DiscordWebhook.execute",
    "ديسكورد_ويبهوك_ويبهوك_ديسكورد_يمبيد": "discord_webhook.webhook.DiscordEmbed",
    "ديسكورد_ويبهوك_ويبهوك_ديسكورد_يمبيد_أضف_يمبيد_فيلد": "discord_webhook.webhook.DiscordEmbed.add_embed_field",
    "ديسكورد_ويبهوك_ويبهوك_ديسكورد_يمبيد_احذف_يمبيد_فيلد": "discord_webhook.webhook.DiscordEmbed.delete_embed_field",
    "ديسكورد_ويبهوك_ويبهوك_ديسكورد_يمبيد_جلب_يمبيد_فيلدس": "discord_webhook.webhook.DiscordEmbed.get_embed_fields",
    "ديسكورد_ويبهوك_ويبهوك_ديسكورد_يمبيد_ضبط_اوثور": "discord_webhook.webhook.DiscordEmbed.set_author",
    "ديسكورد_ويبهوك_ويبهوك_ديسكورد_يمبيد_ضبط_بروفيدير": "discord_webhook.webhook.DiscordEmbed.set_provider",
    "ديسكورد_ويبهوك_ويبهوك_ديسكورد_يمبيد_ضبط_تيتل": "discord_webhook.webhook.DiscordEmbed.set_title",
    "ديسكورد_ويبهوك_ويبهوك_ديسكورد_يمبيد_ضبط_تيميستامب": "discord_webhook.webhook.DiscordEmbed.set_timestamp",
    "ديسكورد_ويبهوك_ويبهوك_ديسكورد_يمبيد_ضبط_ثومبنيل": "discord_webhook.webhook.DiscordEmbed.set_thumbnail",
    "ديسكورد_ويبهوك_ويبهوك_ديسكورد_يمبيد_ضبط_ديسكريبتيون": "discord_webhook.webhook.DiscordEmbed.set_description",
    "ديسكورد_ويبهوك_ويبهوك_ديسكورد_يمبيد_ضبط_فوتير": "discord_webhook.webhook.DiscordEmbed.set_footer",
    "ديسكورد_ويبهوك_ويبهوك_ديسكورد_يمبيد_ضبط_فيديو": "discord_webhook.webhook.DiscordEmbed.set_video",
    "ديسكورد_ويبهوك_ويبهوك_ديسكورد_يمبيد_ضبط_كولور": "discord_webhook.webhook.DiscordEmbed.set_color",
    "ديسكورد_ويبهوك_ويبهوك_ديسكورد_يمبيد_ضبط_ورل": "discord_webhook.webhook.DiscordEmbed.set_url",
    "ديسكورد_ويبهوك_ويبهوك_ديسكورد_يمبيد_ضبط_يماج": "discord_webhook.webhook.DiscordEmbed.set_image",
    "ديسكورد_ويبهوك_ويبهوك_يكسيبتيونس_كولور_نوت_ين_مدى_استثناء": "discord_webhook.webhook_exceptions.ColorNotInRangeException",
}

DISCORD_WEBHOOK_CONSTS = {
}

IMPORT_MODULES = ['discord_webhook', 'discord_webhook.async_webhook', 'discord_webhook.constants', 'discord_webhook.webhook', 'discord_webhook.webhook_exceptions']
IMPORT_CHECK = r"(?<![\w.])(?:discord_webhook)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

DISCORD_WEBHOOK_HELP = [
    "# discord_webhook - مكتبة discord_webhook للغة APL",
]

_DISCORD_WEBHOOK_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _discord_webhook_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in DISCORD_WEBHOOK_CONSTS:
        return DISCORD_WEBHOOK_CONSTS[word]
    if word in DISCORD_WEBHOOK_FUNCS:
        return DISCORD_WEBHOOK_FUNCS[word] + (open_paren or "")
    return match.group(0)


def DISCORD_WEBHOOK_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _DISCORD_WEBHOOK_TOKEN.sub(_discord_webhook_replace, text)
