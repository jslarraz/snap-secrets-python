# Code example from https://gnome.pages.gitlab.gnome.org/libsecret/libsecret-python-examples.html
from gi.repository import Secret

def main():
    EXAMPLE_SCHEMA = Secret.Schema.new("org.mock.type.Store",
        Secret.SchemaFlags.NONE,
        {
            "number": Secret.SchemaAttributeType.INTEGER,
            "string": Secret.SchemaAttributeType.STRING,
            "even": Secret.SchemaAttributeType.BOOLEAN,
        }
    )

    # The attributes used to later lookup the password. These
    # attributes should conform to the schema.
    attributes = {
        "number": "8",
        "string": "eight",
        "even": "true"
    }
    Secret.password_store_sync(EXAMPLE_SCHEMA, attributes, Secret.COLLECTION_DEFAULT,
                               "The label", "the password", None)


if __name__ == "__main__":
    main()