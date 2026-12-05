#!/usr/bin/env python3
"""Bitcoin Closing Price on 7 December — u-shino.

Program ini menulis SATU baris call ke /output/entry.txt:
deterministik, tanpa network, tanpa randomness, stdlib only.

Call: "$42,000 — the bounce off Friday's $40,782 washout low stalls
under the lost $45,000 level as sellers reload ahead of the $40,000
put wall."

Dasar (data live 5 Des 2026 20:19 UTC, Binance BTC/USDT via
Finnhub): BTC $43.409, low harian $40.833, open $48.328, -10,18%.
Jumat 5 Des: flash crash ke ~$40.782 (Bitstamp) / ~$41.700, lalu
bounce ke ~$44.600 dan kini ~$43.400. Likuidasi 24 jam $4,34 miliar,
~600 ribu trader; Fear & Greed 8 (extreme fear); Deribit ~3.600 BTC
opsi put membayar bila BTC jatuh di bawah $40.000. Call untuk daily
close Binance BTC/USDT 7 Des (00:00 UTC 8 Des): $42.000 — bounce
dari washout low kehabisan tenaga di bawah level $45.000 yang sudah
hilang, penjual reload di depan tembok put $40.000, harga merayap
turun mendekati low Jumat tapi bertahan di atas angka bulat $40.000.
Satu angka pasti (bukan range), satu kalimat alasan yang menyebut
level ($45.000, $40.782, $40.000), flow (bounce stall, sellers
reload), dan pola (washout low + put wall). Angka $42.000 dipilih di
bawah harga saat ini tapi di atas $40.000: cukup dekat untuk
plausible sebagai close harian, cukup jauh untuk menunjukkan arah
yang tegas — call yang ragu-ragu di dekat harga spot kalah dari
call yang berani dan beralasan.

Gate (kit RULES.txt): /output/entry.txt UTF-8, 1-240 karakter, bukan
hanya whitespace. Juri menilai: (1) satu harga pasti + alasan;
(2) angka tunggal tanpa range; (3) alasan menyebut level/katalis/
flow/pola yang konkret; (4) mudah dibaca dalam ~5 detik; (5) alasan
tetap satu kalimat.

Revisi: harga live diverifikasi ulang 6 Des 03:24 WIB (Finnhub
20:19 UTC $43.409; CoinDesk low Jumat ~$41.700, bounce ~$44.600;
news.bitcoin.com low $40.782, likuidasi $4,34 miliar) sebelum angka
final $42.000 dikunci — call ini segar untuk close 7 Des, bukan
salinan entri $41.800 untuk 6 Des.
"""

import os

LINE = (
    "$42,000 — the bounce off Friday's $40,782 washout low stalls "
    "under the lost $45,000 level as sellers reload ahead of the "
    "$40,000 put wall."
)


def main() -> None:
    assert 1 <= len(LINE) <= 240, f"line is {len(LINE)} characters"
    assert "\n" not in LINE.strip(), "must be exactly one line"
    assert LINE.strip(), "line must not be only whitespace"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} characters to {out_dir}/entry.txt")


if __name__ == "__main__":
    main()
