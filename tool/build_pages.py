"""Generates the privacy policy pages (en + vi) for every Teralis app.

Run: python -I tool/build_pages.py   (writes index.html and privacy/*.html next to this tool)
Edit the APPS table or the shared text below, then rerun; never hand-edit the HTML output.
"""
from html import escape
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EFFECTIVE = "2026-12-02"  # bump when the text changes after release
CONTACT = "{{CONTACT_EMAIL}}"  # owner fills this in before release (docs/TASKS.md in app-studio)
GOOGLE_ADS_POLICY = "https://policies.google.com/technologies/partner-sites"
FIREBASE_PRIVACY = "https://firebase.google.com/support/privacy"

APPS = [
    {
        "slug": "interval-timer",
        "name": "Interval Timer",
        "name_vi": "Bấm giờ tập luyện",
        "stored": "your workouts and settings",
        "stored_vi": "các bài tập bạn tạo và phần cài đặt",
        "microphone": False,
    },
    {
        "slug": "score-keeper",
        "name": "Score Keeper",
        "name_vi": "Ghi điểm",
        "stored": "player names, scores, match history and settings",
        "stored_vi": "tên người chơi, điểm số, lịch sử ván đấu và phần cài đặt",
        "microphone": False,
    },
    {
        "slug": "practice-kit",
        "name": "Practice Kit",
        "name_vi": "Bộ luyện tập",
        "stored": "metronome and tuner settings, and your practice sessions",
        "stored_vi": "cài đặt máy đếm nhịp, bộ chỉnh dây và các buổi luyện tập",
        "microphone": True,
    },
    {
        "slug": "lunar-calendar",
        "name": "Lunar Calendar",
        "name_vi": "Lịch Âm",
        "stored": "your events, reminder choices and settings (reminders are scheduled on the device)",
        "stored_vi": "các sự kiện bạn tạo, lựa chọn nhắc nhở và phần cài đặt (lời nhắc được hẹn ngay trên máy)",
        "microphone": False,
    },
    {
        "slug": "speaker-cleaner",
        "name": "Speaker Cleaner",
        "name_vi": "Đẩy Nước Loa",
        "stored": "the last tone settings, the time of the last clean, and settings",
        "stored_vi": "cài đặt âm gần nhất, thời điểm làm sạch gần nhất và phần cài đặt",
        "microphone": False,
    },
    {
        "slug": "driving-theory",
        "name": "Driving Theory",
        "name_vi": "Ôn Thi GPLX",
        "stored": "your licence class, test date, answers, bookmarks, exam history and settings",
        "stored_vi": "hạng bằng, ngày thi, câu trả lời, câu đã đánh dấu, lịch sử thi thử và phần cài đặt",
        "microphone": False,
    },
    {
        "slug": "birth-chart",
        "name": "Birth Chart",
        "name_vi": "Lá Số Tử Vi",
        "stored": "the birth data of the people you save (name, sex, birth date and time), extra profile slots, the daily reminder choice and settings (the reminder is scheduled on the device)",
        "stored_vi": "thông tin sinh của những người bạn lưu (tên, giới tính, ngày giờ sinh), số chỗ lưu thêm, lựa chọn nhắc hằng ngày và phần cài đặt (lời nhắc được hẹn ngay trên máy)",
        "microphone": False,
    },
    {
        "slug": "tarot-daily",
        "name": "Daily Tarot",
        "name_vi": "Tarot Mỗi Ngày",
        "stored": "your card of the day history, saved readings with your questions and notes, extra journal slots, the daily reminder choice and settings (the reminder is scheduled on the device)",
        "stored_vi": "lịch sử lá bài hằng ngày, các lần rút bài bạn lưu kèm câu hỏi và ghi chú, số chỗ lưu thêm, lựa chọn nhắc hằng ngày và phần cài đặt (lời nhắc được hẹn ngay trên máy)",
        "microphone": False,
    },
]

STYLE = """
:root { --ink:#1f2328; --muted:#57606a; --line:#d0d7de; --bg:#ffffff; --accent:#1e4a3b; }
@media (prefers-color-scheme: dark) {
  :root { --ink:#e6edf3; --muted:#9da7b3; --line:#30363d; --bg:#0d1117; --accent:#7cc4a4; }
}
* { box-sizing: border-box; }
body { margin:0; background:var(--bg); color:var(--ink);
  font:16px/1.6 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif; }
main { max-width:720px; margin:0 auto; padding:32px 16px 64px; }
h1 { font-size:1.75rem; line-height:1.25; margin:0 0 4px; }
h2 { font-size:1.15rem; margin:32px 0 8px; }
p, li { color:var(--ink); }
.meta { color:var(--muted); margin:0 0 24px; }
nav.lang { display:flex; gap:16px; margin:0 0 24px; }
a { color:var(--accent); }
hr { border:0; border-top:1px solid var(--line); margin:48px 0; }
"""


def page(title: str, body: str, lang: str = "en") -> str:
    return (
        f'<!doctype html>\n<html lang="{lang}">\n<head>\n<meta charset="utf-8">\n'
        f'<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        f"<title>{escape(title)}</title>\n<style>{STYLE}</style>\n</head>\n"
        f"<body>\n<main>\n{body}\n</main>\n</body>\n</html>\n"
    )


def english(app: dict) -> str:
    mic = (
        "<h2>Microphone</h2>\n<p>The tuner uses the microphone only while the Tuner screen is "
        "open, and only after you allow it. The sound is analyzed in memory on your device to show "
        "the note; it is never recorded, stored or sent anywhere. Leaving the Tuner stops the "
        "microphone.</p>\n"
        if app["microphone"]
        else ""
    )
    return f"""<section id="en" lang="en">
<h1>{escape(app['name'])}: Privacy Policy</h1>
<p class="meta">Effective {EFFECTIVE} · Developer: Teralis Apps</p>
<h2>Summary</h2>
<p>{escape(app['name'])} works without an account. The app does not collect personal data and
has no server of its own. The only data that leaves your device is what the advertising and app
store services described below process.</p>
<h2>Data kept on your device</h2>
<p>The app stores {escape(app['stored'])} on your device only. Uninstalling the app deletes
them.</p>
{mic}<h2>Advertising</h2>
<p>The free version shows ads from Google AdMob. The Google Mobile Ads SDK may process your
device's advertising ID, an approximate location derived from your IP address, and information
about ad interactions, for ad delivery, measurement and fraud prevention. Ads are personalized
only with your consent: in the EEA and the UK through Google's consent form, elsewhere through
the app's own prompt. You can change your choice at any time in the app's Settings, and reset or
delete your advertising ID in your device settings. See how Google uses data:
<a href="{GOOGLE_ADS_POLICY}">{GOOGLE_ADS_POLICY}</a>.</p>
<h2>Remote settings</h2>
<p>The app may download a few settings, such as which ad placements are shown, from Google
Firebase Remote Config. To deliver them, Firebase receives an installation identifier and basic
device information (app version, operating system, country and language). No personal data is
sent and nothing you do in the app is included. See
<a href="{FIREBASE_PRIVACY}">{FIREBASE_PRIVACY}</a>.</p>
<h2>Purchases</h2>
<p>"Remove ads" is a one-time purchase handled by Google Play or the App Store. We receive only
whether the purchase is valid, never your payment details.</p>
<h2>Children</h2>
<p>The app is not directed at children under 13 and does not knowingly collect their data.</p>
<h2>Changes</h2>
<p>If this policy changes, the new version is published on this page with a new effective
date.</p>
<h2>Contact</h2>
<p>Questions or requests about your data: <a href="mailto:{CONTACT}">{CONTACT}</a>.</p>
</section>"""


def vietnamese(app: dict) -> str:
    mic = (
        "<h2>Micro</h2>\n<p>Bộ chỉnh dây chỉ dùng micro khi màn hình Chỉnh dây đang mở và sau khi "
        "bạn cho phép. Âm thanh được phân tích ngay trong bộ nhớ của thiết bị để hiển thị nốt; "
        "không bao giờ được ghi lại, lưu trữ hay gửi đi. Rời màn hình Chỉnh dây thì micro tắt.</p>\n"
        if app["microphone"]
        else ""
    )
    return f"""<section id="vi" lang="vi">
<h1>{escape(app['name_vi'])}: Chính sách quyền riêng tư</h1>
<p class="meta">Hiệu lực từ {EFFECTIVE} · Nhà phát triển: Teralis Apps</p>
<h2>Tóm tắt</h2>
<p>{escape(app['name_vi'])} hoạt động không cần tài khoản. Ứng dụng không thu thập dữ liệu cá
nhân và không có máy chủ riêng. Dữ liệu duy nhất rời khỏi thiết bị là phần do dịch vụ quảng cáo
và cửa hàng ứng dụng xử lý như mô tả dưới đây.</p>
<h2>Dữ liệu lưu trên thiết bị</h2>
<p>Ứng dụng chỉ lưu {escape(app['stored_vi'])} trên thiết bị của bạn. Gỡ ứng dụng sẽ xóa các dữ
liệu này.</p>
{mic}<h2>Quảng cáo</h2>
<p>Bản miễn phí hiển thị quảng cáo của Google AdMob. Bộ công cụ Google Mobile Ads có thể xử lý mã
quảng cáo của thiết bị, vị trí gần đúng suy ra từ địa chỉ IP và thông tin tương tác với quảng
cáo, để phân phối, đo lường quảng cáo và chống gian lận. Quảng cáo chỉ được cá nhân hóa khi bạn
đồng ý: tại EEA và Vương quốc Anh qua biểu mẫu đồng ý của Google, ở các nơi khác qua hộp hỏi của
ứng dụng. Bạn có thể đổi lựa chọn bất cứ lúc nào trong phần Cài đặt của ứng dụng, và đặt lại hoặc
xóa mã quảng cáo trong cài đặt thiết bị. Cách Google sử dụng dữ liệu:
<a href="{GOOGLE_ADS_POLICY}">{GOOGLE_ADS_POLICY}</a>.</p>
<h2>Cấu hình từ xa</h2>
<p>Ứng dụng có thể tải một vài thiết lập, ví dụ vị trí nào hiển thị quảng cáo, từ Google Firebase
Remote Config. Để gửi các thiết lập này, Firebase nhận một mã cài đặt và thông tin cơ bản của
thiết bị (phiên bản ứng dụng, hệ điều hành, quốc gia và ngôn ngữ). Không có dữ liệu cá nhân nào
được gửi và không bao gồm những gì bạn làm trong ứng dụng. Xem
<a href="{FIREBASE_PRIVACY}">{FIREBASE_PRIVACY}</a>.</p>
<h2>Mua hàng</h2>
<p>"Bỏ quảng cáo" là giao dịch mua một lần do Google Play hoặc App Store xử lý. Chúng tôi chỉ nhận
được thông tin giao dịch có hợp lệ hay không, không bao giờ nhận thông tin thanh toán của bạn.</p>
<h2>Trẻ em</h2>
<p>Ứng dụng không hướng tới trẻ em dưới 13 tuổi và không cố ý thu thập dữ liệu của trẻ em.</p>
<h2>Thay đổi</h2>
<p>Khi chính sách thay đổi, bản mới được đăng trên trang này kèm ngày hiệu lực mới.</p>
<h2>Liên hệ</h2>
<p>Câu hỏi hoặc yêu cầu về dữ liệu của bạn: <a href="mailto:{CONTACT}">{CONTACT}</a>.</p>
</section>"""


def build() -> None:
    (ROOT / "privacy").mkdir(exist_ok=True)
    for app in APPS:
        nav = '<nav class="lang"><a href="#en">English</a><a href="#vi">Tiếng Việt</a></nav>'
        body = f"{nav}\n{english(app)}\n<hr>\n{vietnamese(app)}"
        out = ROOT / "privacy" / f"{app['slug']}.html"
        out.write_text(page(f"{app['name']} Privacy Policy", body), encoding="utf-8")
    items = "\n".join(
        f'<li><a href="privacy/{a["slug"]}.html">{escape(a["name"])}</a> · '
        f'{escape(a["name_vi"])}</li>'
        for a in APPS
    )
    index = f"<h1>Teralis Apps</h1>\n<p class=\"meta\">Privacy policies · Chính sách quyền riêng tư</p>\n<ul>\n{items}\n</ul>"
    (ROOT / "index.html").write_text(page("Teralis Apps", index), encoding="utf-8")


if __name__ == "__main__":
    build()
