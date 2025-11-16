import os
import ldclient
from ldclient import Context
from ldclient.config import Config
from threading import Lock, Event
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Set sdk_key to your LaunchDarkly SDK key.
sdk_key = os.getenv("LAUNCHDARKLY_SDK_KEY")

# Set feature_flag_key to the feature flag key you want to evaluate.
feature_flag_key = "verbose_logs"

# Track if client has been initialized
_client_initialized = False


def initialize_client():
    """Initialize the LaunchDarkly client if not already initialized"""
    global _client_initialized
    
    if _client_initialized:
        return True
    
    if not sdk_key:
        return False
    
    ldclient.set_config(Config(sdk_key))
    
    # Wait a bit for initialization, but don't block forever
    import time
    max_wait = 5  # seconds
    start_time = time.time()
    
    while not ldclient.get().is_initialized() and (time.time() - start_time) < max_wait:
        time.sleep(0.1)
    
    if ldclient.get().is_initialized():
        _client_initialized = True
        return True
    
    return False


def check_feature_flag(flag_key: str, user_key: str = "api-user", user_name: str = "API User") -> dict:
    """
    Check a feature flag value in LaunchDarkly.
    
    Args:
        flag_key: The feature flag key to check
        user_key: Optional user key for the evaluation context
        user_name: Optional user name for the evaluation context
    
    Returns:
        dict with 'name' and 'enabled' keys, or None if there's an error
    """
    if not initialize_client():
        return None
    
    # Create evaluation context
    context = Context.builder(user_key).kind('user').name(user_name).build()
    
    # Get feature flag value (default to False if not found)
    flag_value = ldclient.get().variation(flag_key, context, False)
    
    return {
        "name": flag_key,
        "enabled": bool(flag_value)
    }


def show_evaluation_result(key: str, value: bool):
    print()
    print(f"*** The {key} feature flag evaluates to {value}")


def show_banner():
    print()
    print("        ██       ")
    print("          ██     ")
    print("      ████████   ")
    print("         ███████ ")
    print("██ LAUNCHDARKLY █")
    print("         ███████ ")
    print("      ████████   ")
    print("          ██     ")
    print("        ██       ")
    print()


class FlagValueChangeListener:
    def __init__(self):
        self.__show_banner = True
        self.__lock = Lock()

    def flag_value_change_listener(self, flag_change):
        with self.__lock:
            if self.__show_banner and flag_change.new_value:
                show_banner()
                self.__show_banner = False

            show_evaluation_result(flag_change.key, flag_change.new_value)


if __name__ == "__main__":
    if not sdk_key:
        print("*** Please set the LAUNCHDARKLY_SDK_KEY env first")
        exit()
    if not feature_flag_key:
        print("*** Please set the LAUNCHDARKLY_FLAG_KEY env first")
        exit()

    ldclient.set_config(Config(sdk_key))

    if not ldclient.get().is_initialized():
        print("*** SDK failed to initialize. Please check your internet connection and SDK credential for any typo.")
        exit()

    print("*** SDK successfully initialized")

    # Set up the evaluation context. This context should appear on your
    # LaunchDarkly contexts dashboard soon after you run the demo.
    context = \
        Context.builder('example-user-key').kind('user').name('Sandy').build()

    flag_value = ldclient.get().variation(feature_flag_key, context, False)
    show_evaluation_result(feature_flag_key, flag_value)

    change_listener = FlagValueChangeListener()
    listener = ldclient.get().flag_tracker \
        .add_flag_value_change_listener(feature_flag_key, context, change_listener.flag_value_change_listener)

    try:
        Event().wait()
    except KeyboardInterrupt:
        pass