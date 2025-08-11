import argparse
import asyncio
import getpass
import re
from email.message import EmailMessage
from typing import Collection, List, Tuple, Union

import aiosmtplib

HOST = "smtp.gmail.com"
CARRIER_MAP = {
    "verizon":    "vtext.com",
    "tmobile":    "tmomail.net",
    "sprint":     "messaging.sprintpcs.com",
    "at&t":       "txt.att.net",
    "boost":      "smsmyboostmobile.com",
    "cricket":    "sms.cricketwireless.net",
    "uscellular": "email.uscc.net",
}


async def send_txt(
    num: Union[str, int],
    carrier: str,
    email: str,
    pword: str,
    msg: str,
    subj: str
) -> Tuple[dict, str]:
    to_email = CARRIER_MAP[carrier]

    message = EmailMessage()
    message["From"] = email
    message["To"]   = f"{num}@{to_email}"
    message["Subject"] = subj
    message.set_content(msg)

    send_kws = dict(
        username=email,
        password=pword,
        hostname=HOST,
        port=587,
        start_tls=True,
    )
    res = await aiosmtplib.send(message, **send_kws)  # type: ignore
    status = "succeeded" if re.search(r"\sOK\s", res[1]) else "failed"
    print(f"→ {status}")
    return res


async def send_txts(
    nums: Collection[Union[str, int]],
    carrier: str,
    email: str,
    pword: str,
    msg: str,
    subj: str
) -> List[Tuple[dict, str]]:
    tasks = [
        send_txt(n, carrier, email, pword, msg, subj)
        for n in set(nums)
    ]
    return await asyncio.gather(*tasks)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="Send SMS via SMTP-to-text gateway"
    )
    parser.add_argument("--email",
                        required=True,
                        help="Your SMTP username (e.g. your Gmail address)")
    parser.add_argument("--password",
                        help="If omitted, you’ll be prompted interactively")
    parser.add_argument("--num",
                        required=True,
                        help="Recipient phone number (digits only)")
    parser.add_argument("--carrier",
                        required=True,
                        choices=CARRIER_MAP.keys(),
                        help="One of: " + ", ".join(CARRIER_MAP.keys()))
    parser.add_argument("--msg",
                        required=True,
                        help="Text message body")
    parser.add_argument("--subj",
                        default="",
                        help="Email subject (optional)")

    args = parser.parse_args()

    _email = args.email
    _pword = args.password or getpass.getpass("Enter SMTP password: ")
    _num     = args.num
    _carrier = args.carrier
    _msg     = args.msg
    _subj    = args.subj

    # choose send_txt or send_txts here
    coro = send_txt(_num, _carrier, _email, _pword, _msg, _subj)
    asyncio.run(coro)