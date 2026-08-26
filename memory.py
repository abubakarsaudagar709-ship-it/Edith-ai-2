import json
import os

from kivy.utils import platform


class PersonalMemory:

    def __init__(self):
        if platform == "android":
            try:
                from android.storage import app_storage_path
                folder = app_storage_path()
            except Exception:
                folder = os.getcwd()
        else:
            folder = os.path.dirname(
                os.path.abspath(__file__)
            )

        self.file = os.path.join(
            folder,
            "edith_memory.json"
        )

        self.data = self.load()

    def load(self):
        default = {
            "creator": "Mr Abubakar Saudagar",
            "owner": "Abubakar",
            "notes": []
        }

        try:
            if os.path.exists(self.file):
                with open(
                    self.file,
                    "r",
                    encoding="utf-8"
                ) as file:
                    saved = json.load(file)

                if isinstance(saved, dict):
                    default.update(saved)

        except Exception:
            pass

        return default

    def save_file(self):
        try:
            with open(
                self.file,
                "w",
                encoding="utf-8"
            ) as file:
                json.dump(
                    self.data,
                    file,
                    indent=2,
                    ensure_ascii=False
                )
        except Exception:
            pass

    def remember(self, text):
        if text not in self.data["notes"]:
            self.data["notes"].append(text)

        self.save_file()

    def get_notes(self):
        return self.data.get("notes", [])

    def open_app(self, name):
        packages = {
            "instagram": "com.instagram.android",
            "whatsapp": "com.whatsapp",
            "youtube": "com.google.android.youtube"
        }

        package_name = packages.get(name)

        if not package_name:
            return "I don't know that app."

        if platform != "android":
            return f"I can open {name.title()} on Android."

        try:
            from jnius import autoclass

            PythonActivity = autoclass(
                "org.kivy.android.PythonActivity"
            )

            activity = PythonActivity.mActivity
            package_manager = activity.getPackageManager()

            intent = package_manager.getLaunchIntentForPackage(
                package_name
            )

            if intent is None:
                return (
                    f"{name.title()} isn't installed "
                    "on this phone."
                )

            activity.startActivity(intent)

            return f"Opening {name.title()}."

        except Exception:
            return f"I couldn't open {name.title()}."
