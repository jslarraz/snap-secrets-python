# Getting started

## Install dependencies

```
sudo apt install python3-gi python3-gi-cairo gir1.2-gtk-4.0
```

## Clone the project and build the snap
```
# Clone the project
git clone https://github.com/jslarraz/snap-secrets-python.git
cd snap-secrets-python

# Build the snap
snapcraft pack

# Install the snap
sudo snap install --dangerous snap-secrets-python_0.1.0_amd64.snap 
```

## Using GObject Introspection

Run locally
```
python3 snap_secrets_python/libsecret.py
```

If everything worked fine, you can see that a new entry has been added to the
default keyring for the libsecret application

![libsecret-local.png](images/libsecret-local.png)

Run the snap
```
# Run from the snap
snap-secrets-python.libsecret
```

When running from a strictly confined snap, the application behaves in the
same way as before. However, inspecting the Login keyring we can observe how
a new entry was created via the secret-portal.

![libsecret-portal.png](images/libsecret-portal.png)

## Using python-keyring

Run locally
```
python3 snap_secrets_python/python_keyring.py
```

If everything worked fine, you can see that a new entry has been added to the
default keyring for the snap-secrets-python application

![keyring-local.png](images/keyring-local.png)

Run the snap
```
# Run from the snap
snap-secrets-python.python-keyring
```

When running from a strictly confined snap, the application behaves in the
same way as before. However, inspecting the Login keyring we can observe how
a new entry was created via the secret-portal.

![keyring-portal.png](images/keyring-portal.png)
