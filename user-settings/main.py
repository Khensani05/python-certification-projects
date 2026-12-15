test_settings = {
    'theme': 'dark',
    'notifications': 'enabled',
    'volume': 'high'
}

def add_setting(settings, new_setting):
    key, value = new_setting

    key = key.lower()
    value = value.lower()

    if key in settings:
        return f"Setting '{key}' already exists! Cannot add a new setting with this name."

    settings[key] = value

    return f"Setting '{key}' added with value '{value}' successfully!"

    

def update_setting(test_settings, new_settings):
    key, value = new_settings

    key = key.lower()
    value = value.lower()

    if key in test_settings:
        test_settings[key] = value
        return f"Setting '{key}' updated to '{value}' successfully!"
    else:
        return f"Setting '{key}' does not exist! Cannot update a non-existing setting."

def delete_setting(test_settings, new_settings):

    key = new_settings
    key = key.lower()

    if key in test_settings:
        del test_settings[key]
        return f"Setting '{key}' deleted successfully!"
    else:
        return f"Setting not found!"


def view_settings(test_settings):
    if not test_settings:
        return "No settings available."
    else:
        display_settings = "Current User Settings:\n"

        for key, value in test_settings.items():
            setting = f"{key.capitalize()}: {value}\n"
            display_settings += setting

        return display_settings


print(add_setting(test_settings, ('LANGUAGE', 'ENGLISH')))
print(update_setting(test_settings, ('LANGUAGE', 'GerMan')))
print(delete_setting({'theme': 'light'}, 'theme'))

print(view_settings(test_settings))
print(test_settings)