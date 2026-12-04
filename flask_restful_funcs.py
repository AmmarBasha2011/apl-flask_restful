"""مولّد تلقائياً — مكتبة flask_restful لـ APL.

مكتبة flask_restful للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية flask_restful، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

FLASK_RESTFUL_FUNCS = {
    "فلاسك_ريستفول_ابورت": "flask_restful.abort",
    "فلاسك_ريستفول_ابي": "flask_restful.Api",
    "فلاسك_ريستفول_ابي_أضف_ريساورك": "flask_restful.Api.add_resource",
    "فلاسك_ريستفول_ابي_اوتبوت": "flask_restful.Api.output",
    "فلاسك_ريستفول_ابي_خطأ_راوتير": "flask_restful.Api.error_router",
    "فلاسك_ريستفول_ابي_ريبريسينتاتيون": "flask_restful.Api.representation",
    "فلاسك_ريستفول_ابي_ريساورك": "flask_restful.Api.resource",
    "فلاسك_ريستفول_ابي_ماك_ريسبونس": "flask_restful.Api.make_response",
    "فلاسك_ريستفول_ابي_ميدياتيبيس": "flask_restful.Api.mediatypes",
    "فلاسك_ريستفول_ابي_ميدياتيبيس_ميثود": "flask_restful.Api.mediatypes_method",
    "فلاسك_ريستفول_ابي_هاندل_خطأ": "flask_restful.Api.handle_error",
    "فلاسك_ريستفول_ابي_ورل_فور": "flask_restful.Api.url_for",
    "فلاسك_ريستفول_ابي_وناوثوريزيد": "flask_restful.Api.unauthorized",
    "فلاسك_ريستفول_ابي_ونس_يندبوينت": "flask_restful.Api.owns_endpoint",
    "فلاسك_ريستفول_ابي_ينيت_اب": "flask_restful.Api.init_app",
    "فلاسك_ريستفول_ريبريسينتاتيونس_جسون_اوتبوت_جسون": "flask_restful.representations.json.output_json",
    "فلاسك_ريستفول_ريساورك": "flask_restful.Resource",
    "فلاسك_ريستفول_ريساورك_ديسباتش_ريكويست": "flask_restful.Resource.dispatch_request",
    "فلاسك_ريستفول_ريقبارس_ارجومينت": "flask_restful.reqparse.Argument",
    "فلاسك_ريستفول_ريقبارس_ارجومينت_بارس": "flask_restful.reqparse.Argument.parse",
    "فلاسك_ريستفول_ريقبارس_ارجومينت_ساورك": "flask_restful.reqparse.Argument.source",
    "فلاسك_ريستفول_ريقبارس_ارجومينت_كونفيرت": "flask_restful.reqparse.Argument.convert",
    "فلاسك_ريستفول_ريقبارس_ارجومينت_هاندل_فاليداتيون_خطأ": "flask_restful.reqparse.Argument.handle_validation_error",
    "فلاسك_ريستفول_ريقبارس_ريكويست_بارسير": "flask_restful.reqparse.RequestParser",
    "فلاسك_ريستفول_ريقبارس_ريكويست_بارسير_أضف_ارجومينت": "flask_restful.reqparse.RequestParser.add_argument",
    "فلاسك_ريستفول_ريقبارس_ريكويست_بارسير_احذف_ارجومينت": "flask_restful.reqparse.RequestParser.remove_argument",
    "فلاسك_ريستفول_ريقبارس_ريكويست_بارسير_انسخ": "flask_restful.reqparse.RequestParser.copy",
    "فلاسك_ريستفول_ريقبارس_ريكويست_بارسير_بارس_ارجس": "flask_restful.reqparse.RequestParser.parse_args",
    "فلاسك_ريستفول_ريقبارس_ريكويست_بارسير_ريبلاك_ارجومينت": "flask_restful.reqparse.RequestParser.replace_argument",
    "فلاسك_ريستفول_ريقبارس_ناميسباك": "flask_restful.reqparse.Namespace",
    "فلاسك_ريستفول_فيلدس_إلى_مارشالابل_نوع": "flask_restful.fields.to_marshallable_type",
    "فلاسك_ريستفول_فيلدس_اربيتراري": "flask_restful.fields.Arbitrary",
    "فلاسك_ريستفول_فيلدس_اربيتراري_فورمات": "flask_restful.fields.Arbitrary.format",
    "فلاسك_ريستفول_فيلدس_بولين": "flask_restful.fields.Boolean",
    "فلاسك_ريستفول_فيلدس_بولين_فورمات": "flask_restful.fields.Boolean.format",
    "فلاسك_ريستفول_فيلدس_تاريخ_ووقت": "flask_restful.fields.DateTime",
    "فلاسك_ريستفول_فيلدس_تاريخ_ووقت_فورمات": "flask_restful.fields.DateTime.format",
    "فلاسك_ريستفول_فيلدس_ثابت": "flask_restful.fields.Fixed",
    "فلاسك_ريستفول_فيلدس_ثابت_فورمات": "flask_restful.fields.Fixed.format",
    "فلاسك_ريستفول_فيلدس_جلب_قيمة": "flask_restful.fields.get_value",
    "فلاسك_ريستفول_فيلدس_راو": "flask_restful.fields.Raw",
    "فلاسك_ريستفول_فيلدس_راو_اوتبوت": "flask_restful.fields.Raw.output",
    "فلاسك_ريستفول_فيلدس_راو_فورمات": "flask_restful.fields.Raw.format",
    "فلاسك_ريستفول_فيلدس_عشري": "flask_restful.fields.Float",
    "فلاسك_ريستفول_فيلدس_عشري_فورمات": "flask_restful.fields.Float.format",
    "فلاسك_ريستفول_فيلدس_فورماتيد_نص": "flask_restful.fields.FormattedString",
    "فلاسك_ريستفول_فيلدس_فورماتيد_نص_اوتبوت": "flask_restful.fields.FormattedString.output",
    "فلاسك_ريستفول_فيلدس_قائمة": "flask_restful.fields.List",
    "فلاسك_ريستفول_فيلدس_قائمة_اوتبوت": "flask_restful.fields.List.output",
    "فلاسك_ريستفول_فيلدس_قائمة_فورمات": "flask_restful.fields.List.format",
    "فلاسك_ريستفول_فيلدس_مارشالينج_استثناء": "flask_restful.fields.MarshallingException",
    "فلاسك_ريستفول_فيلدس_نص": "flask_restful.fields.String",
    "فلاسك_ريستفول_فيلدس_نص_فورمات": "flask_restful.fields.String.format",
    "فلاسك_ريستفول_فيلدس_نيستيد": "flask_restful.fields.Nested",
    "فلاسك_ريستفول_فيلدس_نيستيد_اوتبوت": "flask_restful.fields.Nested.output",
    "فلاسك_ريستفول_فيلدس_هل_ينديكسابل_بوت_نوت_نص": "flask_restful.fields.is_indexable_but_not_string",
    "فلاسك_ريستفول_فيلدس_ورل": "flask_restful.fields.Url",
    "فلاسك_ريستفول_فيلدس_ورل_اوتبوت": "flask_restful.fields.Url.output",
    "فلاسك_ريستفول_فيلدس_ينتيجير": "flask_restful.fields.Integer",
    "فلاسك_ريستفول_فيلدس_ينتيجير_فورمات": "flask_restful.fields.Integer.format",
    "فلاسك_ريستفول_مارشال": "flask_restful.marshal",
    "فلاسك_ريستفول_مارشال_ويث": "flask_restful.marshal_with",
    "فلاسك_ريستفول_مارشال_ويث_فيلد": "flask_restful.marshal_with_field",
    "فلاسك_ريستفول_وتيلس_كريبتو_إنشاء_سيفير": "flask_restful.utils.crypto.create_cipher",
    "فلاسك_ريستفول_وتيلس_كريبتو_حشو": "flask_restful.utils.crypto.pad",
    "فلاسك_ريستفول_وتيلس_كريبتو_ديكريبت": "flask_restful.utils.crypto.decrypt",
    "فلاسك_ريستفول_وتيلس_كريبتو_ستريب": "flask_restful.utils.crypto.strip",
    "فلاسك_ريستفول_وتيلس_كريبتو_ينكريبت": "flask_restful.utils.crypto.encrypt",
    "فلاسك_ريستفول_وتيلس_كورس_كروسدومين": "flask_restful.utils.cors.crossdomain",
    "فلاسك_ريستفول_وتيلس_هتب_ستاتوس_ميساج": "flask_restful.utils.http_status_message",
    "فلاسك_ريستفول_وتيلس_ونباك": "flask_restful.utils.unpack",
    "فلاسك_ريستفول_ينبوتس_بوسيتيف": "flask_restful.inputs.positive",
    "فلاسك_ريستفول_ينبوتس_بولين": "flask_restful.inputs.boolean",
    "فلاسك_ريستفول_ينبوتس_تاريخ": "flask_restful.inputs.date",
    "فلاسك_ريستفول_ينبوتس_تاريخ_ووقت_فروم_رفك_822": "flask_restful.inputs.datetime_from_rfc822",
    "فلاسك_ريستفول_ينبوتس_تاريخ_ووقت_فروم_يسو_8601": "flask_restful.inputs.datetime_from_iso8601",
    "فلاسك_ريستفول_ينبوتس_ريجيكس": "flask_restful.inputs.regex",
    "فلاسك_ريستفول_ينبوتس_صحيح_مدى": "flask_restful.inputs.int_range",
    "فلاسك_ريستفول_ينبوتس_طبيعي": "flask_restful.inputs.natural",
    "فلاسك_ريستفول_ينبوتس_ورل": "flask_restful.inputs.url",
    "فلاسك_ريستفول_ينبوتس_يسو_8601_ينتيرفال": "flask_restful.inputs.iso8601interval",
}

FLASK_RESTFUL_CONSTS = {
    "فلاسك_ريستفول_ريبريسينتاتيونس_جسون_PY3": "flask_restful.representations.json.PY3",
    "فلاسك_ريستفول_فيلدس_ROUND_HALF_EVEN": "flask_restful.fields.ROUND_HALF_EVEN",
    "فلاسك_ريستفول_وتيلس_PY3": "flask_restful.utils.PY3",
    "فلاسك_ريستفول_وتيلس_كريبتو_BLOCK_SIZE": "flask_restful.utils.crypto.BLOCK_SIZE",
    "فلاسك_ريستفول_وتيلس_كريبتو_بادينج": "flask_restful.utils.crypto.PADDING",
    "فلاسك_ريستفول_وتيلس_كريبتو_ينتيروبت": "flask_restful.utils.crypto.INTERRUPT",
}

IMPORT_MODULES = ['flask_restful', 'flask_restful.fields', 'flask_restful.inputs', 'flask_restful.representations.json', 'flask_restful.reqparse', 'flask_restful.utils', 'flask_restful.utils.cors', 'flask_restful.utils.crypto']
IMPORT_CHECK = r"(?<![\w.])(?:flask_restful)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

FLASK_RESTFUL_HELP = [
    "# flask_restful - مكتبة flask_restful للغة APL",
]

_FLASK_RESTFUL_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _flask_restful_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in FLASK_RESTFUL_CONSTS:
        return FLASK_RESTFUL_CONSTS[word]
    if word in FLASK_RESTFUL_FUNCS:
        return FLASK_RESTFUL_FUNCS[word] + (open_paren or "")
    return match.group(0)


def FLASK_RESTFUL_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _FLASK_RESTFUL_TOKEN.sub(_flask_restful_replace, text)
