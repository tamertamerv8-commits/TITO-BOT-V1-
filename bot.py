
# =================================
#          TITO BOT V1
#       Messenger Bot Project
# =================================

BOT_NAME = "TITO BOT V1"
PREFIX = "!"

# إعدادات البوت
settings = {
    "welcome": True,
    "goodbye": True,
    "group_name": "TITO BOT V1"
}

admins = set()


def help_menu():
    return """
╔════════════════════╗
       TITO BOT V1
╚════════════════════╝

!مساعدة  - قائمة الأوامر
!اسم     - عرض اسم المجموعة
!ترحيب   - تفعيل الترحيب
!وداع    - تفعيل التوديع
!معلومات - معلومات البوت

إدارة المجموعة:
!طرد     - طلب طرد عضو
!صورة    - طلب تغيير الصورة
"""


def execute_command(command, is_admin=False):

    if not command.startswith(PREFIX):
        return None

    command = command[len(PREFIX):].strip()

    if command == "مساعدة":
        return help_menu()

    if command == "معلومات":
        return f"""
اسم البوت: {BOT_NAME}
الإصدار: V1
الحالة: يعمل
"""

    if command == "اسم":
        return f"اسم المجموعة: {settings['group_name']}"

    if command == "ترحيب":
        if not is_admin:
            return "هذا الأمر للمشرفين فقط."

        settings["welcome"] = True
        return "تم تفعيل الترحيب."

    if command == "وداع":
        if not is_admin:
            return "هذا الأمر للمشرفين فقط."

        settings["goodbye"] = True
        return "تم تفعيل التوديع."

    if command in ["طرد", "صورة"]:
        return (
            "هذه العملية تحتاج إلى واجهة "
            "رسمية تدعم إدارة مجموعات Messenger."
        )

    return "الأمر غير معروف. اكتب !مساعدة"


def welcome_member(name):
    if settings["welcome"]:
        return f"أهلاً وسهلاً {name} في المجموعة!"


def goodbye_member(name):
    if settings["goodbye"]:
        return f"إلى اللقاء {name}!"


if __name__ == "__main__":
    print(f"{BOT_NAME} is ready!")
    print(help_menu())

    while True:
        command = input("TITO > ")

        if command.lower() == "exit":
            break

        print(execute_command(command, is_admin=True))

