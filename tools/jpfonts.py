"""見本の道具（generate_sample_pdfs・simulate_scan_and_grade）で使う日本語フォント。

アプリに置いたフォント → Linux の IPA フォント → Windows の標準フォント の順に探す。
samples/output の見本は IPA フォントで作ったもの。別のフォントで作り直すと見た目が変わる。
"""

from pathlib import Path

_BUNDLED = (Path(__file__).resolve().parent.parent / "src/examapp/assets/fonts/ipaexg.ttf", 0)
_IPA = Path("/usr/share/fonts/opentype/ipafont-gothic")
_MS = Path("C:/Windows/Fonts/msgothic.ttc")  # 0 = MS ゴシック（等幅）、1 = MS P ゴシック


def _find(cands: list[tuple[Path, int]]) -> tuple[str, int]:
    for path, index in cands:
        if path.exists():
            return str(path), index
    raise FileNotFoundError("日本語フォントが見つかりません（IPA ゴシックを入れてください）")


# (ファイル, TTC の中の番号)
MONO = _find([_BUNDLED, (_IPA / "ipag.ttf", 0), (_MS, 0)])
PROP = _find([_BUNDLED, (_IPA / "ipagp.ttf", 0), (_MS, 1)])
