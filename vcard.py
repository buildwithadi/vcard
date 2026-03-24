import qrcode
from PIL import Image, ImageDraw, ImageFont
import os


# ─────────────────────────────────────────────
#   FILL IN YOUR DETAILS HERE
# ─────────────────────────────────────────────

CONTACT = {
    "first_name":   "Aakash",
    "last_name":    "Chauhan",
    "organization": "Grid Sphere",
    "designation":  "CEO and Co-Founder",
    "phone":        "+91 8219765685",
    "email":        "aakash.ac133@gmail.com",
    "website":      "https://www.gridsphere.in",
    "address":      "Graphic Era University, Bell Road, Clement Town, Dehradun, Uttrakhand - 248001",
    "note":         "Let's connect!",
}

OUTPUT_FILE = "contact_qr.png"   # Output filename
QR_BOX_SIZE = 5                  # Pixel density of each QR module (keep as is)
QR_BORDER   = 4                  # White border around QR (min recommended: 4)
QR_SIZE     = 200                # ✅ Final QR width in pixels (change this to resize)

# ─────────────────────────────────────────────


def build_vcard(c: dict) -> str:
    lines = [
        "BEGIN:VCARD",
        "VERSION:3.0",
        f"N:{c['last_name']};{c['first_name']};;;",
        f"FN:{c['first_name']} {c['last_name']}",
    ]
    if c.get("organization"):  lines.append(f"ORG:{c['organization']}")
    if c.get("designation"):   lines.append(f"TITLE:{c['designation']}")
    if c.get("phone"):         lines.append(f"TEL;TYPE=CELL:{c['phone']}")
    if c.get("email"):         lines.append(f"EMAIL:{c['email']}")
    if c.get("website"):       lines.append(f"URL:{c['website']}")
    if c.get("linkedin"):      lines.append(f"URL;TYPE=LinkedIn:{c['linkedin']}")
    if c.get("address"):       lines.append(f"ADR;TYPE=WORK:;;{c['address']};;;;")
    if c.get("note"):          lines.append(f"NOTE:{c['note']}")
    lines.append("END:VCARD")
    return "\r\n".join(lines)


def generate_qr(vcard_string: str, output_path: str):
    qr = qrcode.QRCode(
        version=None,
        error_correction=qrcode.constants.ERROR_CORRECT_L,  # ✅ L = least redundancy = fewer cells = smaller QR pattern
        box_size=QR_BOX_SIZE,
        border=QR_BORDER,
    )
    qr.add_data(vcard_string)
    qr.make(fit=True)

    qr_image = qr.make_image(
        fill_color="#1a1a2e",
        back_color="#ffffff"
    ).convert("RGB")

    # ✅ Resize QR to desired output size (keeps aspect ratio — QR is always square)
    qr_image = qr_image.resize((QR_SIZE, QR_SIZE), Image.NEAREST)

    qr_w, qr_h = qr_image.size
    final_image = Image.new("RGB", (qr_w, qr_h), "#ffffff")
    final_image.paste(qr_image, (0, 0))
    final_image.save(output_path)
    print(f"\n✅ QR Code saved as: {os.path.abspath(output_path)}")
    print(f"   Size: {final_image.size[0]}x{final_image.size[1]} px")
    print(f"\n📱 How to use:")
    print(f"   1. Print this QR code on your visiting card")
    print(f"   2. Anyone who scans it will be prompted to save your contact")
    print(f"   3. Works on iPhone & Android — no app needed!\n")


def main():
    print("🔨 Building vCard...")
    vcard = build_vcard(CONTACT)
    print("📦 vCard Preview:")
    print("─" * 40)
    print(vcard)
    print("─" * 40)
    print("\n🎨 Generating QR Code...")
    generate_qr(vcard, OUTPUT_FILE)


if __name__ == "__main__":
    main()