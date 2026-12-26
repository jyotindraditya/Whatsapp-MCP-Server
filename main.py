import argparse

from whatsapp.messages import send_whatsapp_message


def main():
    parser = argparse.ArgumentParser(
        description="WhatsApp Desktop automation"
    )

    parser.add_argument("contact", help="WhatsApp contact name")
    parser.add_argument("message", help="Message to send")

    args = parser.parse_args()

    try:
        send_whatsapp_message(args.contact, args.message)

    except Exception as error:
        print("\nERROR:", error)


if __name__ == "__main__":
    main()
