import keyring
from keyring.backends import libsecret


def main():
    # Force libsecret backend
    keyring.set_keyring(libsecret.Keyring())

    SERVICE = "snap-secrets-python-keyring"
    USERNAME = "jorge"

    keyring.set_password(SERVICE, USERNAME, "my-secret")


if __name__ == "__main__":
    main()