from pathlib import Path

import json

import qrcode


def escape_wifi_value(value: str) -> str:
    # Wi-Fi QR形式で特別扱いされる文字をエスケープ
    for char in ("\\", ";", ",", '"', ":"):
        value = value.replace(char, f"\\{char}")
    return value


def load_wifi_settings(path: Path = Path("wi-fi-setting.json")) -> tuple[str, str, bool]:
    with path.open(encoding="utf-8") as f:
        data = json.load(f)

    ssid = data["ssid"]
    password = data["ps"]
    hidden = data.get("hidden", False)

    if not ssid:
        raise ValueError("SSIDは空にできません")

    return ssid, password, hidden


def main() -> None:
    ssid, password, hidden = load_wifi_settings()

    wifi_data = (
        f"WIFI:"
        f"T:WPA;"
        f"S:{escape_wifi_value(ssid)};"
        f"P:{escape_wifi_value(password)};"
        f"H:{str(hidden).lower()};;"
    )

    qr = qrcode.QRCode(
        error_correction=qrcode.constants.ERROR_CORRECT_M,
        box_size=12,
        border=4,
    )
    qr.add_data(wifi_data)
    qr.make(fit=True)

    output_path = Path("img/wifi_qr.png")
    image = qr.make_image(fill_color="black", back_color="white")
    image.save(output_path)

    print(f"生成しました: {output_path.resolve()}")


if __name__ == "__main__":
    main()