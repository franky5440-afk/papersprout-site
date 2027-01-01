#!/usr/bin/env python3
"""Generate the Papersprout site (static HTML, no JS). Run: python3 build.py
All page text lives in this file; edit here, then re-run."""
import os
import re

BASE = "https://franky5440-afk.github.io/papersprout-site/"
EMAIL = "franky5440@hotmail.com"
UPDATED = "2027-01-01"
VERSION = "1.0"
ROOT = os.path.dirname(os.path.abspath(__file__))

# Set to True once the app is live on the App Store, then re-run.
APP_STORE_LIVE = False
APP_STORE_URL = "https://apps.apple.com/app/id6854957630"

# Every button, screen and scene name quoted on the site.
# Values without a note are copied from the app's String Catalogs (App/Resources/*.xcstrings, 1.0 (3)).
UI = {
    # key: (en, zh)
    "my_cards": ("My cards", "我的卡片"),
    "make": ("Make a card", "做一張"),
    "pick_photo": ("Choose a photo", "選一張照片"),
    "change_photo": ("Change photo", "換照片"),
    "photo_tips": ("Photo tips", "照片小提示"),
    "size": ("Size", "大小"),
    "left_right": ("Left and right", "左右"),
    "start_trial": ("Start 7-Day Free Trial", "開始 7 天免費試用"),
    "buy": ("Buy Full Version Now", "直接買完整版"),
    "restore": ("Restore Purchases", "恢復購買"),
    "retry": ("Try Again", "重試"),
    "greeting": ("Greeting", "祝福語"),
    "use_default": ("Use the suggested words", "用預設的字"),
    "no_words": ("No words", "清空"),
    "open_edit": ("Open the card", "打開看看"),   # on the editing screen
    "play": ("Play", "打開看看"),                 # on the open-card screen
    "send": ("Send to family", "傳給家人"),
    "print_open": ("Print it", "印出來"),          # on the open-card screen
    "print": ("Print", "列印"),                    # on the print screen
    "share_pdf": ("Share PDF", "分享 PDF"),
    "video": ("Video", "影片"),
    "picture": ("Picture", "圖片"),
    "save": ("Save to Photos", "存到相簿"),
    "cancel": ("Cancel", "取消"),
    "open_settings": ("Open Settings", "打開設定"),
    "edit": ("Edit", "修改"),
    "delete": ("Delete", "刪除"),
    "other_photo": ("Choose another", "換一張"),
    "use_whole": ("Use the whole photo", "整張放進去"),
    "settings": ("Settings", "設定"),
    "sound": ("Sound", "聲音"),
    "haptics": ("Vibration", "震動"),
    "tab_photo": ("Photo", "照片"),
    "tab_scene": ("Scene", "場景"),
    "tab_text": ("Words", "文字"),
    "note": ("Write a little more (optional)", "想多寫幾句（可不寫）"),
    "signature": ("Signature", "署名"),
    "sc_cny": ("Lunar New Year", "過年"),
    "sc_bday": ("Birthday", "生日"),
    "sc_everyday": ("Everyday", "平常日"),
    "sc_valentine": ("Valentine's Day", "情人節"),
    "sc_thanks": ("Thank You", "謝謝你"),
    "sc_baby": ("New Baby", "新生兒"),
    "sc_wedding": ("Wedding", "婚禮"),
    "sc_pet": ("Pets", "毛小孩"),
    "sc_winter": ("Winter", "冬天與聖誕"),
    "sc_grad": ("Graduation", "畢業"),
    "sc_trip": ("Travel", "出遊"),
    "sc_cheer": ("Cheer Up", "加油打氣"),
}

SITE = {
    "en": {
        "lang": "en", "name": "Papersprout",
        "nav": [("guide", "Guide"), ("support", "Support"), ("privacy", "Privacy")],
        "switch": "中文", "switch_lang": "zh-Hant",
        "meta": {
            "index": ("Papersprout: Stand-Up Cards", "Turn a photo into a stand-up card on your iPhone or iPad. The person or pet is cut out and stands up when the card opens. Send it as a video or print a real paper card."),
            "guide": ("User guide · Papersprout", "How to make a card, choose a scene and colors, write a greeting and a note, send it to family, and print, cut and glue a real stand-up card."),
            "support": ("Support · Papersprout", "Contact and common questions about Papersprout: restoring a purchase, what happens after the free trial, and when no person is found in a photo."),
            "privacy": ("Privacy policy · Papersprout", "Papersprout collects no data and has no account. Your photos stay on your device and are never uploaded by the app."),
        },
    },
    "zh": {
        "lang": "zh-Hant", "name": "立立卡",
        "nav": [("guide", "使用說明"), ("support", "支援"), ("privacy", "隱私權")],
        "switch": "English", "switch_lang": "en",
        "meta": {
            "index": ("立立卡：照片變立體卡片", "在 iPhone 或 iPad 上把照片做成立體卡片。照片裡的人或寵物會剪下來，打開卡片就站起來。能存成影片傳給家人，也能印出來剪貼成真的卡片。"),
            "guide": ("使用說明 · 立立卡", "用立立卡做卡片、選場景和配色、寫祝福語和內頁留言、傳給家人，以及列印、剪、貼出一張真的立體卡。"),
            "support": ("支援 · 立立卡", "立立卡的聯絡方式與常見問題：恢復購買、試用到期會怎樣、照片裡找不到人怎麼辦。"),
            "privacy": ("隱私權政策 · 立立卡", "立立卡不收集資料、不用帳號，照片留在你的裝置上，App 不會上傳。"),
        },
    },
}

# In page text, {key} is replaced by the UI label of the same key.
EN = {}
ZH = {}

EN["index"] = """
<h1>Papersprout: Stand-Up Cards</h1>
<p class="meta">Turn a photo into a stand-up card on your iPhone or iPad.</p>
<p>Choose a photo. The person or pet in it is cut out and placed inside a card. Open the card and they stand up. No craft skills needed.</p>
<ul>
<li><strong>Your photo, standing up.</strong> The cut-out is made on your device, from your own photo.</li>
<li><strong>Look around it.</strong> Tilt your iPhone or swipe sideways to see the layers from the side.</li>
<li><strong>Your own words.</strong> Write a greeting on the front sign, and a longer note with your name inside the card. Or tap a suggested line and change it.</li>
<li><strong>Send it or make it real.</strong> Save a short video of the card opening, or print it on A4 or Letter paper, then cut and glue it.</li>
<li><strong>Made for iPhone Duo too.</strong> The card stands up as far as you open the phone. On other iPhones and on iPad you swipe.</li>
</ul>
<h2>12 scenes, each in 3 color themes</h2>
%(scenes)s
<p><strong>App Store:</strong> %(store)s Free download, 7-day free trial, then a one-time US$2.99 unlock. No subscription.</p>
<p class="actions"><a class="%(guidecls)s" href="guide/">Read the user guide</a> <a class="btn" href="support/">Support</a></p>
<p><a href="privacy/">Privacy policy</a></p>
"""

ZH["index"] = """
<h1>立立卡：照片變立體卡片</h1>
<p class="meta">在 iPhone 或 iPad 上把照片做成立體卡片。</p>
<p>選一張照片，裡面的人或寵物會剪下來，站進卡片裡。打開卡片，他就站起來。手不巧也做得出來。</p>
<ul>
<li><strong>你的照片站起來。</strong>用你自己的照片，在你的裝置上把人剪下來。</li>
<li><strong>左右看得到側面。</strong>把 iPhone 左右傾斜，或用手指左右滑，看一層一層的紙。</li>
<li><strong>寫你想說的話。</strong>前面的牌子寫祝福語，卡片裡面還能留一段話、簽上名字。也可以點一句範例再改。</li>
<li><strong>傳出去，或做成真的。</strong>把開卡的樣子存成短影片，或印在 A4、Letter 紙上，剪一剪、貼一貼。</li>
<li><strong>iPhone Duo 也好玩。</strong>手機打開多少，卡片就站多少。其他 iPhone 和 iPad 用手指滑。</li>
</ul>
<h2>12 個場景，每個 3 種配色</h2>
%(scenes)s
<p><strong>App Store：</strong>%(store)s免費下載、7 天免費試用，之後一次付清 US$2.99 解鎖。沒有訂閱。</p>
<p class="actions"><a class="%(guidecls)s" href="guide/">看使用說明</a> <a class="btn" href="support/">支援</a></p>
<p><a href="privacy/">隱私權政策</a></p>
"""

EN["guide"] = """
<h1>User guide</h1>
<p class="meta">For Papersprout 1.0 on iPhone and iPad (iOS 18 / iPadOS 18 or later).</p>
<p><a href="#make">Make a card</a> · <a href="#open">Open it</a> · <a href="#send">Send or post it</a> · <a href="#paper">Print a real card</a> · <a href="#ipad">iPad</a> · <a href="#duo">iPhone Duo</a> · <a href="#trial">Trial and full version</a></p>

<h2>First time</h2>
<ol>
<li>Open Papersprout. The first screen explains the 7-day free trial and the one-time price.</li>
<li>Tap <strong>{start_trial}</strong>. It costs nothing. (Or tap <strong>{buy}</strong> to unlock it right away.)</li>
<li>A sample card opens by itself so you can see how it works. Then tap <strong>{pick_photo}</strong>.</li>
</ol>

<h2 id="make">Make a card</h2>
<p>The controls under the card are grouped into <strong>{tab_photo}</strong>, <strong>{tab_scene}</strong> and <strong>{tab_text}</strong>.</p>
<h3>Photo</h3>
<ol>
<li>On <strong>{my_cards}</strong>, tap <strong>{make}</strong> and choose a picture. The people or pets in it are cut out and stand in the card. Papersprout gets only the photo you pick. To use a different one later, tap <strong>{change_photo}</strong>.</li>
<li>If several were found, all are included. Tap one to take it out, and tap again to put it back. At least one stays.</li>
<li>Use two fingers on the card to change the size of the cut-out and move it left or right. You can also use the <strong>{size}</strong> and <strong>{left_right}</strong> sliders under <strong>{tab_photo}</strong>. If you keep enlarging a tall, narrow figure, the lower part is trimmed so the face gets bigger. Heads and the people at the sides are never cut off. In a wide group photo everyone stays smaller, because the card is only so wide.</li>
</ol>
<p>Photos that stand up best are face-on, taken at eye level, and show the full or upper body. The <strong>?</strong> button (<strong>{photo_tips}</strong>) shows examples. If nobody is found, you can tap <strong>{other_photo}</strong> or <strong>{use_whole}</strong>, which puts your whole picture in the card inside a rounded arch.</p>
<h3>Scene and colors</h3>
<ol>
<li>Under <strong>{tab_scene}</strong>, swipe sideways and pick one of the 12 scenes. All are open from the start.</li>
<li>Below the scenes, tap one of the color dots. Each scene has 3 color themes; the cover, the card, all the layers and the front sign change together.</li>
</ol>
%(scenes)s
<p><strong>{sc_wedding}</strong> also suits anniversaries, and <strong>{sc_cheer}</strong> also works as a get-well card.</p>
<h3>Greeting, note and signature</h3>
<ol>
<li><strong>{greeting}</strong> is the short line on the front sign: up to 24 English characters (14 in Chinese). Emoji work. It also appears on the cover.</li>
<li>Each scene has suggested lines. Tap one to fill it in, then change it if you like. Words you typed yourself stay when you switch scenes. Tap <strong>{no_words}</strong> to have no sign, or <strong>{use_default}</strong> to go back.</li>
<li><strong>{note}</strong> is for a longer message inside the card, on the base in front of the standing layers: up to 120 English characters (60 in Chinese), on up to 4 lines. Add your name under <strong>{signature}</strong> (up to 12 characters). There are example notes to start from.</li>
</ol>
<p>Your changes are saved automatically. Tap <strong>{open_edit}</strong> to see the finished card. To change or remove a card later, touch and hold it on <strong>{my_cards}</strong>, then choose <strong>{edit}</strong> or <strong>{delete}</strong>. Deleting asks you first.</p>

<h2 id="open">Open the card</h2>
<ol>
<li>Tap a card on <strong>{my_cards}</strong>.</li>
<li>Slide your finger up or down to open and close it. It stays where you let go.</li>
<li>Tilt your iPhone left or right, or slide your finger left or right, to see the side of the layers. After a swipe the card eases back. With Reduce Motion turned on, the card does not follow tilting.</li>
<li>Tap the note on the base of the card to read it larger.</li>
<li>Tap <strong>{play}</strong> to watch it open once.</li>
</ol>
<p>You hear paper and feel a light tap. Turn <strong>{sound}</strong> or <strong>{haptics}</strong> off in <strong>{settings}</strong>. Sound follows your device's silent setting.</p>

<h2 id="send">Send it or post it</h2>
<ol>
<li>Open a card and tap <strong>{send}</strong>.</li>
<li>Choose <strong>{video}</strong> (vertical 9:16, about 6 seconds of the card opening, with sound) or <strong>{picture}</strong> (the open card).</li>
<li>While the video is being made you can tap <strong>{cancel}</strong>.</li>
<li>Tap <strong>{send}</strong> at the bottom to open the system share sheet and send it to a messaging app or a social app. Or tap <strong>{save}</strong> first and post it from there. Saving asks only for permission to add photos.</li>
</ol>
<p>If you wrote a note, the video is a few seconds longer and ends with the note in full. The other person receives a video or a picture. They don't need Papersprout, but they cannot open and close the card themselves. No watermark is added.</p>

<h2 id="paper">Print and assemble a real paper card</h2>
<h3>What you need</h3>
<ul>
<li>A printer and two sheets of A4 or Letter paper. Thicker paper, about 200 gsm, stands up better.</li>
<li>Scissors or a craft knife, glue (a glue stick is fine) and, if you have one, a ruler to help with folding.</li>
</ul>
<h3>Print</h3>
<ol>
<li>Open a card and tap <strong>{print_open}</strong>. Pick A4 or Letter.</li>
<li>Tap <strong>{print}</strong>. Print both pages at <strong>100%%</strong> (actual size). Do not use “fit to page”, or the pieces will not line up. You can also tap <strong>{share_pdf}</strong> and print from another device.</li>
</ol>
<p>Page 1 is the base card, with your note if you wrote one and labelled boxes that show where things are glued. Page 2 has the three stand-up layers (1, 2, 3) and five support strips (A1, A2, B, C1, C2). Strips ending in 1 go on the left and strips ending in 2 on the right. The print uses the color theme you chose.</p>
<p>Strip B holds the photo cut-out, and it is attached in one of two ways, depending on the photo and scene: to the upright half of the base card, or to the front of layer 1. <strong>Look for the box labelled B on your own pages</strong> and follow it.</p>
<h3>Assemble</h3>
<ol>
<li><strong>Cut</strong> along all solid lines: the base card, the three layers and the five strips.</li>
<li><strong>Fold</strong> along all dashed lines: the base card in half, the grey tab under each layer, and the grey ends of each strip.</li>
<li><strong>Glue the support strips</strong>, in the order A1, A2, B, C1, C2. Glue one grey end of each to its place: A1 and A2 to the boxes with the same name on the upright half of the base card; B to the box labelled B, which is on the base card or on the front of layer 1; C1 and C2 to the boxes with the same name on the front of layer 1, in its lower left and lower right corners (layer 3 hides them later). Leave the other end free.</li>
<li><strong>Stick down the layers</strong>, 1 first, then 2, then 3. Glue each layer's grey tab to the box with the same number on the flat half of the base card. Then glue the free strip ends to the back of the layer they reach: A1 and A2 to layer 1, B to layer 2, C1 and C2 to layer 3.</li>
<li>Let the glue dry with the card open, then close it gently. Open it again and everything stands up.</li>
</ol>

<h2 id="ipad">iPad</h2>
<p>Papersprout works on iPad (iPadOS 18 or later) with the same features as on iPhone.</p>
<ul>
<li>When the window is wide, you edit on the left and see a larger card on the right. In a narrow window you get the same single column as on iPhone.</li>
<li>On the open card, slide your finger up or down to open and close it, and left or right to see the side.</li>
<li>Turning the iPad or resizing the window does not reset your card.</li>
</ul>

<h2 id="duo">iPhone Duo</h2>
<p>On iPhone Duo (iOS 27.1 or later), the card stands up as far as you open the phone. On other iPhones and on iPad you slide your finger instead.</p>
<ul>
<li><strong>Closed:</strong> the outer screen shows the card's cover.</li>
<li><strong>Half-open:</strong> the card's fold sits on the phone's fold, with the standing layers above and the base below. The view does not follow tilting here.</li>
<li><strong>Fully open, upright:</strong> a larger card.</li>
<li><strong>Fully open, sideways:</strong> edit on the left, preview on the right.</li>
</ul>
<p>Changing how the phone is folded does not reset your card, scene, words or how far the card is open.</p>

<h2 id="trial">Free trial and the full version</h2>
<ul>
<li>Free download with a 7-day free trial.</li>
<li>Then a one-time US$2.99 purchase unlocks the full version. No subscription, and nothing is charged automatically. The app shows the price for your country.</li>
<li>After the trial, you can't make new cards or edit existing ones without the full version.</li>
<li>Cards you already made can still be viewed, opened, shared and printed, and <strong>{settings}</strong> still works.</li>
<li>If the trial ends while you are making a card, you can finish it: scene, colors, greeting, note, signature, size and position can still be changed. You <strong>can't change the photo</strong> (if the card has no photo yet, you can choose the first one). Once you leave the editing screen, that card is locked like the others.</li>
</ul>
"""

ZH["guide"] = """
<h1>使用說明</h1>
<p class="meta">適用立立卡 1.0，iPhone 和 iPad（iOS 18／iPadOS 18 以上）。</p>
<p><a href="#make">做卡片</a> · <a href="#open">打開卡片</a> · <a href="#send">傳出去或分享</a> · <a href="#paper">印成真的卡片</a> · <a href="#ipad">iPad</a> · <a href="#duo">iPhone Duo</a> · <a href="#trial">試用與完整版</a></p>

<h2>第一次使用</h2>
<ol>
<li>打開立立卡，第一個畫面會說明 7 天免費試用和一次付清的價格。</li>
<li>按<strong>{start_trial}</strong>，不用花錢。（想直接解鎖的話，按<strong>{buy}</strong>。）</li>
<li>示範卡會自己打開給你看。接著按<strong>{pick_photo}</strong>。</li>
</ol>

<h2 id="make">做卡片</h2>
<p>卡片下面的編輯區分成<strong>{tab_photo}</strong>、<strong>{tab_scene}</strong>、<strong>{tab_text}</strong>三部分。</p>
<h3>照片</h3>
<ol>
<li>在<strong>{my_cards}</strong>按<strong>{make}</strong>，挑一張圖。裡面的人或寵物會剪下來，站進卡片裡。立立卡只拿得到你挑的那一張。之後想換，按<strong>{change_photo}</strong>。</li>
<li>如果找到好幾個，會全部放進去。點一下可以拿掉，再點一下加回來。至少要留一個。</li>
<li>在卡片上用兩隻手指調整大小和左右位置，也可以用<strong>{tab_photo}</strong>裡的<strong>{size}</strong>、<strong>{left_right}</strong>拉桿調。瘦高的人繼續放大，會從下面裁成半身，臉就會變大；頭頂和左右兩邊的人都不會被切掉。一排很多人的合照，因為卡片寬度有限，每個人會比較小。</li>
</ol>
<p>正面、平視、全身或半身的照片，站起來最好看。<strong>？</strong>按鈕（<strong>{photo_tips}</strong>）有示意圖。如果找不到人，可以按<strong>{other_photo}</strong>，或按<strong>{use_whole}</strong>，整張照片會剪成圓角拱形放進卡片。</p>
<h3>場景和配色</h3>
<ol>
<li>在<strong>{tab_scene}</strong>左右滑，從 12 個場景挑一個。一開始全部都能選。</li>
<li>點場景下面的色點換配色。每個場景有 3 種配色，封面、卡片、三層紙和祝福語牌一起換。</li>
</ol>
%(scenes)s
<p><strong>{sc_wedding}</strong>也適合紀念日，<strong>{sc_cheer}</strong>也可以當早日康復的卡片。</p>
<h3>祝福語、內頁留言和署名</h3>
<ol>
<li><strong>{greeting}</strong>是前面牌子上的短句：中文最多 14 字，英文最多 24 個字元，可以用表情符號。同一句話也會印在封面。</li>
<li>每個場景都有範例句，點一下就填進去，還可以再改。自己打的字，換場景也不會被蓋掉。不想要牌子就按<strong>{no_words}</strong>，想改回來按<strong>{use_default}</strong>。</li>
<li><strong>{note}</strong>是給你寫長一點的內頁留言，印在卡片裡面、底板最前面：中文最多 60 字，英文最多 120 個字元，最多 4 行。名字寫在<strong>{signature}</strong>（最多 12 字）。也有範例可以點。</li>
</ol>
<p>改了會自動存。按<strong>{open_edit}</strong>看做好的樣子。之後要改或刪，在<strong>{my_cards}</strong>長按那張卡片，再選<strong>{edit}</strong>或<strong>{delete}</strong>。刪除前會先問你。</p>

<h2 id="open">打開卡片</h2>
<ol>
<li>在<strong>{my_cards}</strong>點一張卡片。</li>
<li>手指上下滑，卡片就跟著打開、闔上，放手會停在原地。</li>
<li>把 iPhone 左右傾斜，或用手指左右滑，可以看到紙層的側面。手指放開後會慢慢回正。開了「減少動態效果」時，卡片不跟著傾斜。</li>
<li>點一下底板上的留言，可以放大看全文。</li>
<li>按<strong>{play}</strong>看它自己打開一次。</li>
</ol>
<p>打開時有紙張聲和很輕的震動。可以在<strong>{settings}</strong>把<strong>{sound}</strong>或<strong>{haptics}</strong>關掉。聲音跟著裝置的靜音設定。</p>

<h2 id="send">傳出去或分享</h2>
<ol>
<li>打開一張卡片，按<strong>{send}</strong>。</li>
<li>選<strong>{video}</strong>（直式 9:16，約 6 秒的開卡過程，有聲音）或<strong>{picture}</strong>（打開的樣子）。</li>
<li>影片製作中可以按<strong>{cancel}</strong>。</li>
<li>按下面的<strong>{send}</strong>打開系統的分享選單，傳到通訊 App 或社群 App；也可以先按<strong>{save}</strong>，再從相簿貼出去。存檔時只要求「新增照片」的權限。</li>
</ol>
<p>寫了內頁留言的話，影片會多幾秒，結尾看得到全文。對方收到的是影片或圖片，不用安裝立立卡也能看，但不能自己打開、闔上卡片。成品上不會加浮水印。</p>

<h2 id="paper">列印並組裝一張真的紙卡</h2>
<h3>要準備的東西</h3>
<ul>
<li>印表機，和兩張 A4 或 Letter 紙。紙厚一點比較挺，建議約 200 磅（200 gsm）。</li>
<li>剪刀或美工刀、膠水（口紅膠就可以）。有尺的話，摺起來更整齊。</li>
</ul>
<h3>列印</h3>
<ol>
<li>打開一張卡片，按<strong>{print_open}</strong>，選 A4 或 Letter。</li>
<li>按<strong>{print}</strong>，兩頁都用 <strong>100%%</strong>（實際大小）列印。不要選「符合紙張大小」，不然零件會對不起來。也可以按<strong>{share_pdf}</strong>，拿到別的裝置上印。</li>
</ol>
<p>第 1 頁是底卡，上面有你寫的內頁留言，以及告訴你要貼哪裡的編號框。第 2 頁是三片立體零件（1、2、3）和五條支撐條（A1、A2、B、C1、C2）。尾數 1 的支撐條在左邊，2 在右邊。印出來的顏色跟你選的配色一樣。</p>
<p>支撐條 B 撐住照片剪出來的主角，接法有兩種，看照片和場景而定：接在底卡直立那一半，或接在第 1 層正面。<strong>請找你那兩頁上標 B 的框</strong>，照著貼。</p>
<h3>組裝步驟</h3>
<ol>
<li><strong>剪：</strong>沿著所有實線剪下底卡、三片零件和五條支撐條。</li>
<li><strong>摺：</strong>沿著所有虛線摺。底卡對摺、每片零件下面的灰色貼邊、每條支撐條兩端的灰色部分。</li>
<li><strong>貼支撐條：</strong>照 A1、A2、B、C1、C2 的順序，每條先貼一端的灰色部分。A1、A2 貼到底卡直立那一半上同名稱的框；B 貼到標 B 的框（可能在底卡，也可能在第 1 層正面）；C1、C2 貼到第 1 層正面左下角和右下角同名稱的框（組好後會被第 3 層擋住）。另一端先不要貼。</li>
<li><strong>貼三層零件：</strong>先第 1 層，再第 2 層，最後第 3 層。把每片的灰色貼邊貼到底卡平放那一半上同號碼的框。接著把支撐條剩下的一端貼到它碰得到的那一層背面：A1、A2 接第 1 層，B 接第 2 層，C1、C2 接第 3 層。</li>
<li>卡片打開放著等膠水乾，再輕輕闔上。再次打開，全部就站起來了。</li>
</ol>

<h2 id="ipad">iPad</h2>
<p>立立卡可以在 iPad（iPadOS 18 以上）上使用，功能跟 iPhone 一樣。</p>
<ul>
<li>視窗寬的時候，左邊編輯、右邊看大卡片；視窗窄的時候，跟 iPhone 一樣是單欄。</li>
<li>在打開卡片的畫面，手指上下滑打開、闔上，左右滑看側面。</li>
<li>轉方向或改視窗大小，做到一半的卡片不會重置。</li>
</ul>

<h2 id="duo">iPhone Duo</h2>
<p>在 iPhone Duo（iOS 27.1 以上）上，手機打開多少，卡片就站多少。其他 iPhone 和 iPad 改用手指滑。</p>
<ul>
<li><strong>闔上：</strong>外螢幕顯示卡片封面。</li>
<li><strong>半開：</strong>卡片的摺線對著手機的摺線，上半是站起來的景，下半是底板。這時畫面不跟著傾斜。</li>
<li><strong>全開、直拿：</strong>放大的卡片。</li>
<li><strong>全開、橫拿：</strong>左邊編輯，右邊預覽。</li>
</ul>
<p>改變手機打開的角度或方向，做到一半的卡片、場景、文字和打開的程度都不會重置。</p>

<h2 id="trial">免費試用與完整版</h2>
<ul>
<li>免費下載，有 7 天免費試用。</li>
<li>之後一次付清 US$2.99 解鎖完整版。沒有訂閱，也不會自動扣款。App 裡顯示的是你所在地區的價格。</li>
<li>試用到期後，沒有完整版就不能做新卡片，也不能修改卡片。</li>
<li>已經做好的卡片照樣能看、打開、分享和列印，<strong>{settings}</strong>也照常可用。</li>
<li>到期時正在做的那張可以做完：場景、配色、祝福語、內頁留言、署名、大小與位置都還能改，但<strong>不能換照片</strong>（那張還沒放過照片的話，可以選第一張）。離開編輯畫面後，那張也跟其他卡片一樣鎖住。</li>
</ul>
"""

EN["support"] = """
<h1>Support</h1>
<p>Need help? Email us and include your device model, iOS or iPadOS version and what you were trying to do.</p>
<p class="actions"><a class="cta" href="mailto:%(mail)s">%(mail)s</a></p>
<p>Most questions are answered in the <a href="../guide/">user guide</a>.</p>
<h2>Common questions</h2>
<h3>How do I restore my purchase?</h3>
<ol>
<li>Sign in with the same Apple account you bought with.</li>
<li>Open Papersprout, go to <strong>{settings}</strong>, then tap <strong>{restore}</strong>.</li>
</ol>
<p><strong>{restore}</strong> is also on the first screen about the trial.</p>
<h3>What happens when the free trial ends?</h3>
<p>You can no longer make new cards or edit cards until you buy the full version. Cards you already made can still be viewed, opened, shared and printed. A card you are making when the trial ends can be finished, but its photo can no longer be changed. See <a href="../guide/#trial">trial and full version</a>.</p>
<h3>Will I be charged automatically?</h3>
<p>No. The trial is free and does not turn into a payment. You pay only if you choose to buy the full version, once. There is no subscription.</p>
<h3>The person in my photo is not found</h3>
<ul>
<li>Tap <strong>{other_photo}</strong> and try a clearer picture: face-on, at eye level, well lit, and easy to tell apart from the background.</li>
<li>Or tap <strong>{use_whole}</strong>. Your whole picture goes into the card inside a rounded arch.</li>
</ul>
<h3>Someone I don't want is in the card</h3>
<p>Under <strong>{tab_photo}</strong>, tap that person to take them out. Tap again to bring them back.</p>
<h3>The price does not load</h3>
<p>Check your internet connection and tap <strong>{retry}</strong>. This is only about loading the price and purchases through Apple.</p>
<h3>The printed pieces don't fit</h3>
<p>Print both pages at 100%% (actual size), not “fit to page”. Strip B can attach in two ways, so follow the box labels on your own pages. See the <a href="../guide/#paper">printing steps</a>.</p>
<h3>I can't save to Photos</h3>
<p>You may have declined the permission. Tap <strong>{open_settings}</strong> and allow Papersprout to add photos, or use <strong>{send}</strong> instead.</p>
<h3>Are my photos uploaded?</h3>
<p>No. The cut-out is made on your device and the app never uploads your photos. See the <a href="../privacy/">privacy policy</a>.</p>
<h3>Does it work on iPad?</h3>
<p>Yes. It works on iPad (iPadOS 18 or later) with the same features. There is no account and no sync between devices.</p>
<h3>How do I delete a card?</h3>
<p>Touch and hold it on <strong>{my_cards}</strong> and choose <strong>{delete}</strong>. Its photo and cut-out are deleted with it. Videos and pictures you already saved to Photos stay there.</p>
"""

ZH["support"] = """
<h1>支援</h1>
<p>需要協助嗎？請寄信給我們，信裡附上你的裝置型號、iOS 或 iPadOS 版本，以及你想做什麼。</p>
<p class="actions"><a class="cta" href="mailto:%(mail)s">%(mail)s</a></p>
<p>大部分的問題都能在<a href="../guide/">使用說明</a>找到答案。</p>
<h2>常見問題</h2>
<h3>怎麼恢復購買？</h3>
<ol>
<li>用當初購買的同一個 Apple 帳號登入。</li>
<li>打開立立卡，進<strong>{settings}</strong>，按<strong>{restore}</strong>。</li>
</ol>
<p>第一個說明試用的畫面上也有<strong>{restore}</strong>。</p>
<h3>試用到期會怎樣？</h3>
<p>在買完整版之前，不能做新卡片，也不能修改卡片。已經做好的卡片照樣能看、打開、分享和列印。到期時正在做的那張可以做完，但不能再換照片。詳見<a href="../guide/#trial">試用與完整版</a>。</p>
<h3>會自動扣款嗎？</h3>
<p>不會。試用是免費的，到期不會變成收費。只有你自己選擇購買完整版才會付款，而且只付一次，沒有訂閱。</p>
<h3>照片裡找不到人怎麼辦？</h3>
<ul>
<li>按<strong>{other_photo}</strong>，改用清楚一點的照片：正面、平視、光線充足、和背景分得清楚。</li>
<li>或按<strong>{use_whole}</strong>，整張照片會剪成圓角拱形放進卡片。</li>
</ul>
<h3>卡片裡出現了我不想要的人</h3>
<p>在<strong>{tab_photo}</strong>點那個人就能拿掉，再點一下加回來。</p>
<h3>價格一直讀不出來</h3>
<p>請確認網路，再按<strong>{retry}</strong>。這只跟透過 Apple 讀取價格和購買有關。</p>
<h3>印出來的零件對不起來</h3>
<p>兩頁都要用 100%%（實際大小）列印，不要選「符合紙張大小」。支撐條 B 有兩種接法，請照你那兩頁上的編號框貼。請看<a href="../guide/#paper">列印步驟</a>。</p>
<h3>存不進相簿</h3>
<p>可能是之前沒有允許權限。按<strong>{open_settings}</strong>，允許立立卡新增照片，或改用<strong>{send}</strong>。</p>
<h3>我的照片會上傳嗎？</h3>
<p>不會。剪人是在你的裝置上做的，App 不會上傳你的照片。請看<a href="../privacy/">隱私權政策</a>。</p>
<h3>可以用在 iPad 嗎？</h3>
<p>可以。iPad（iPadOS 18 以上）上的功能一樣。沒有帳號，不同裝置之間不會同步。</p>
<h3>怎麼刪掉卡片？</h3>
<p>在<strong>{my_cards}</strong>長按那張卡片，選<strong>{delete}</strong>，它的照片和剪影會一起刪掉。已經存到相簿的影片和圖片會留在相簿。</p>
"""

EN["privacy"] = """
<h1>Privacy policy</h1>
<p class="meta">Last updated %(date)s</p>
<h2>The short version</h2>
<p>Papersprout doesn't collect any data. There is no account, no analytics, no ads and no third-party code, and the app does not send your photos or cards anywhere.</p>
<h2>What stays on your device</h2>
<p>The photos you pick, the cut-outs made from them, your cards, greetings, notes, signatures and settings are stored on your device. The cut-out is made on the device. We can't see any of it. A card's photo and cut-out are removed when you delete the card or delete the app. If you back up your device with iCloud or a computer, Apple's backup may include app data.</p>
<h2>Photos, sharing and printing</h2>
<p>You pick a photo with Apple's photo picker, so Papersprout receives only that photo and does not ask to see your library. To save a video or picture, it asks only for permission to add to your library. When you choose Share or Print, the file goes to the app, person or printer you select.</p>
<h2>Motion</h2>
<p>While a card is open, the app reads how the device is tilted so the card can turn with it. This is used only on the screen at that moment; it is not saved or sent.</p>
<h2>Links</h2>
<p>The guide, support and privacy links in Settings open in your web browser.</p>
<h2>Purchases</h2>
<p>Purchases, including the free trial, are handled by Apple through the App Store. We don't receive your payment details or your Apple account information.</p>
<h2>Children</h2>
<p>Papersprout doesn't collect data from anyone, including children.</p>
<h2>Changes</h2>
<p>If this policy changes, the new version will be posted on this page with a new date.</p>
<h2>Contact</h2>
<p>Questions? Email <a href="mailto:%(mail)s">%(mail)s</a>.</p>
"""

ZH["privacy"] = """
<h1>隱私權政策</h1>
<p class="meta">最後更新 %(date)s</p>
<h2>重點先說</h2>
<p>立立卡不收集任何資料。沒有帳號、沒有分析工具、沒有廣告、沒有第三方程式碼，App 也不會把你的照片或卡片傳到任何地方。</p>
<h2>留在你裝置上的東西</h2>
<p>你挑的照片、剪出來的人、你的卡片、祝福語、內頁留言、署名和設定，都存在你的裝置上。剪人是在裝置上做的，這些我們都看不到。刪掉卡片或刪除 App 時，那張卡的照片和剪影就會刪掉。如果你用 iCloud 或電腦備份裝置，Apple 的備份可能包含 App 的資料。</p>
<h2>照片、分享與列印</h2>
<p>挑照片用的是 Apple 的照片挑選畫面，立立卡只會拿到你挑的那一張，不會要求看整個相簿。存影片或圖片時，只要求「新增到相簿」的權限。按分享或列印時，檔案會交給你選的 App、對象或印表機。</p>
<h2>裝置傾斜</h2>
<p>打開卡片時，App 會讀取裝置傾斜的方向，讓卡片跟著轉一點。只在當下用來畫畫面，不會儲存，也不會傳出去。</p>
<h2>連結</h2>
<p>設定裡的說明書、支援、隱私權政策連結，會用網頁瀏覽器打開。</p>
<h2>購買</h2>
<p>購買（包含免費試用）由 Apple 透過 App Store 處理。我們拿不到你的付款資料，也拿不到你的 Apple 帳號資料。</p>
<h2>兒童</h2>
<p>立立卡不向任何人收集資料，包括兒童。</p>
<h2>變更</h2>
<p>如果這份政策有變動，新版會連同新的日期貼在這一頁。</p>
<h2>聯絡我們</h2>
<p>有問題嗎？請寄信到 <a href="mailto:%(mail)s">%(mail)s</a>。</p>
"""

CONTENT = {"en": EN, "zh": ZH}

# Cutting mat (SPEC 6.5): green mat with grid lines, white work board, yellow ruler.
CSS = """:root { --mat:#0c6157; --board:#ffffff; --ink:#0b2e2a; --soft:#4c6b67; --link:#0c6157; --line:#0c6157; --tint:#e4f2ef; --yellow:#ffe03a; --onyellow:#0b2e2a; }
@media (prefers-color-scheme: dark) { :root { --mat:#083f39; --board:#10211f; --ink:#eaf5f2; --soft:#a9c6c0; --link:#7fd8c6; --line:#4fb3a0; --tint:#193532; } }
* { box-sizing: border-box; }
html { color-scheme: light dark; background:var(--mat); }
body { margin:0; min-height:100vh; color:var(--ink); font:17px/1.7 -apple-system, BlinkMacSystemFont, "PingFang TC", "Noto Sans TC", "Helvetica Neue", Arial, sans-serif; overflow-wrap:break-word; background-color:var(--mat); background-image:linear-gradient(#ffffff54 1px,transparent 1px),linear-gradient(90deg,#ffffff54 1px,transparent 1px),linear-gradient(#ffffff1f 1px,transparent 1px),linear-gradient(90deg,#ffffff1f 1px,transparent 1px); background-size:65px 65px,65px 65px,13px 13px,13px 13px; }
.page { max-width:760px; margin:0 auto; padding:16px 12px 40px; }
header { display:flex; justify-content:space-between; align-items:center; gap:10px; flex-wrap:wrap; margin-bottom:14px; }
header a { background:#ffffff; color:#0b2e2a; text-decoration:none; border-radius:3px; }
header a.brand { font-weight:800; font-size:20px; padding:4px 12px; }
nav { display:flex; flex-wrap:wrap; gap:6px; }
nav a { font-size:15px; font-weight:600; padding:4px 10px; }
main { position:relative; background:var(--board); border-radius:4px; padding:32px 18px 24px; box-shadow:0 10px 24px #021a1780; }
main::before { content:""; position:absolute; left:0; right:0; top:0; height:10px; border-radius:4px 4px 0 0; background:var(--yellow) repeating-linear-gradient(90deg,#0b2e2a 0 1px,transparent 1px 7.8px) 0 0/100% 6px no-repeat; }
h1 { font-size:28px; line-height:1.3; margin:0 0 8px; }
h2 { font-size:22px; line-height:1.35; margin:36px 0 10px; padding-bottom:6px; border-bottom:4px solid var(--line); }
h3 { font-size:18px; margin:24px 0 4px; }
p.meta { color:var(--soft); margin-top:0; }
a { color:var(--link); }
ul, ol { padding-left:24px; }
li { margin:6px 0; }
ul.chips { list-style:none; display:flex; flex-wrap:wrap; gap:8px; padding:0; margin:12px 0; }
ul.chips li { margin:0; border:1.5px dashed var(--line); border-radius:3px; padding:2px 10px; font-size:15px; }
.actions { display:flex; flex-wrap:wrap; gap:10px; }
.actions a, a.cta { display:inline-block; max-width:100%; overflow-wrap:anywhere; font-weight:700; text-decoration:none; border-radius:4px; }
a.cta { background:var(--yellow); color:var(--onyellow); padding:10px 34px 10px 18px; clip-path:polygon(0 0,calc(100% - 18px) 0,100% 50%,calc(100% - 18px) 100%,0 100%); }
a.btn { background:var(--board); color:var(--ink); border:2px solid var(--line); padding:8px 18px; }
a.cta:focus-visible { box-shadow:inset 0 0 0 3px var(--onyellow); }
footer { margin-top:40px; padding-top:12px; border-top:1.5px dashed var(--line); color:var(--soft); font-size:14px; }
@media (min-width:700px) { .page { padding-top:28px; } main { padding:44px 40px 32px; } h1 { font-size:34px; } }
"""

LLMS = """# Papersprout: Stand-Up Cards（立立卡：照片變立體卡片）

> Papersprout is an iPhone and iPad app that turns a photo into a stand-up (3D) greeting card. The person or pet in the user's own photo is cut out on the device and stands up when the card opens, between layered paper scenery (12 scenes, 3 color themes each). Cards can be sent as a short video or picture, or printed, cut and glued into a real paper card. Free download, 7-day free trial, then a one-time US$2.99 unlock. No subscription, no ads, no account and no data collection. Interface languages: English and Traditional Chinese.

- App Store: %(store)s
- Pricing: Free download, 7-day free trial, then one-time US$2.99 unlock
- Last updated: %(date)s, version %(ver)s
- Platform: iPhone and iPad, iOS 18 / iPadOS 18 or later. Works on both iPhone and iPad. On iPhone Duo (iOS 27.1 or later) the card stands up as far as the phone is opened; on other iPhones and on iPad you slide your finger
- iPad: same features; wide window shows editing on the left and the card on the right; no sync between devices
- Data: stays on the device; no account; the app does not upload anything (purchases are handled by Apple)
- Making a card: choose one photo; tap a subject to remove or restore it; two fingers (or the Size and Left and right sliders) to resize and move; enlarging a tall, narrow figure trims it from the bottom to a half-body shot, never the head or the sides; choose a scene and one of its 3 color themes; best photos are face-on, eye-level, full or half body
- Greeting (optional): short line on the front sign and cover, up to 14 Chinese or 24 English characters; each scene has suggested lines that can be tapped and edited
- Note and signature (optional): longer message on the base inside the card, up to 60 Chinese or 120 English characters on up to 4 lines, signature up to 12 characters; tap it on the open card to read it larger; included in the video ending and the printed base page
- Viewing: slide up or down to open and close; tilt the iPhone or slide left or right to see the side of the layers
- No person found: choose another photo, or put the whole photo in the card inside a rounded arch
- Scenes: %(scenes)s
- Sharing: about 6 second vertical 9:16 (1080x1920) video with sound (a few seconds longer when the card has a note), or 1080x1350 picture, through the system share sheet to messaging or social apps, or saved to Photos first; the recipient gets a video or picture, does not need the app and cannot open or close the card; no watermark
- Printing: two A4 or Letter pages, print at 100%%, paper of about 200 gsm; cut solid lines, fold dashed lines, glue grey areas to the box with the same label; glue one end of each support strip first (A1 A2 B C1 C2; 1 = left, 2 = right; C1 and C2 have boxes on the front of layer 1, lower left and right corners; strip B, which holds the cut-out, attaches either to the base card or to the front of layer 1, so follow the box labelled B), then layers 1, 2, 3, gluing the other strip ends to A to 1, B to 2, C to 3
- After the trial: making and editing cards is locked; existing cards can still be viewed, opened, shared and printed; a card being made when the trial ends can be finished (scene, colors, words, size and position), but its photo cannot be changed, except choosing the first photo if it has none; nothing is charged automatically
- Restore purchases: Settings > Restore Purchases (also on the trial screen)
- Not supported: AR (the card is not placed in the camera view), accounts, cloud storage or sync, social features, subscriptions, ads, photo filters or retouching, reminders, generating images or greetings

## Docs
- [User guide](%(base)sguide/)
- [Support](%(base)ssupport/)
- [Privacy policy](%(base)sprivacy/)

## 中文
- [使用說明](%(base)szh/guide/)
- [支援](%(base)szh/support/)
- [隱私權政策](%(base)szh/privacy/)
"""

README = """# papersprout-site

User guide, support and privacy policy for the Papersprout app (iPhone and iPad). Plain HTML, no JavaScript, no analytics, no cookies. Generated by `build.py` (run `python3 build.py`; edit text there, not in the HTML).

- Button and scene names are in the `UI` dictionary at the top of `build.py`.
- When the app is live, set `APP_STORE_LIVE = True` and re-run.
"""


def store_html(lang):
    if APP_STORE_LIVE:
        if lang == "zh":
            return '<a class="cta" href="%s">到 App Store 下載立立卡</a> ' % APP_STORE_URL
        return '<a class="cta" href="%s">Download Papersprout on the App Store</a> ' % APP_STORE_URL
    return "即將上架。" if lang == "zh" else "Coming soon."


def labels(text, lang):
    """Replace {key} with the UI label; an unknown key raises."""
    i = 1 if lang == "zh" else 0
    return re.sub(r"\{(\w+)\}", lambda m: UI[m.group(1)][i].replace("&", "&amp;"), text)


def scene_list(lang):
    i = 1 if lang == "zh" else 0
    return '<ul class="chips">%s</ul>' % "".join("<li>%s</li>" % v[i].replace("&", "&amp;")
                                              for k, v in UI.items() if k.startswith("sc_"))


def page_path(lang, key):
    base = "zh/" if lang == "zh" else ""
    return base + ("" if key == "index" else key + "/")


def url(lang, key):
    return BASE + page_path(lang, key)


def render(lang, key):
    s = SITE[lang]
    up = "../" * page_path(lang, key).count("/")

    def rel(l, k):
        return (up + page_path(l, k)) or "./"

    nav = "".join('<a href="%s">%s</a>' % (rel(lang, k), t) for k, t in s["nav"])
    other = "en" if lang == "zh" else "zh"
    nav += '<a href="%s" lang="%s">%s</a>' % (rel(other, key), s["switch_lang"], s["switch"])
    title, desc = s["meta"][key]
    body = labels(CONTENT[lang][key], lang) % {"mail": EMAIL, "date": UPDATED, "store": store_html(lang),
                                            "scenes": scene_list(lang), "guidecls": "btn" if APP_STORE_LIVE else "cta"}
    updated = ("最後更新 " if lang == "zh" else "Last updated ") + UPDATED
    return """<!DOCTYPE html>
<html lang="%s">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="color-scheme" content="light dark">
<title>%s</title>
<meta name="description" content="%s">
<link rel="canonical" href="%s">
<link rel="alternate" hreflang="en" href="%s">
<link rel="alternate" hreflang="zh-Hant" href="%s">
<meta name="theme-color" content="#0c6157" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#083f39" media="(prefers-color-scheme: dark)">
<link rel="stylesheet" href="%sstyle.css">
</head>
<body>
<div class="page">
<header><a class="brand" href="%s">%s</a><nav>%s</nav></header>
<main>%s
<footer>&copy; 2027 Tzu-Yang Lin · %s</footer>
</main>
</div>
</body>
</html>
""" % (s["lang"], title, desc, url(lang, key), url("en", key), url("zh", key), up,
       rel(lang, "index"), s["name"], nav, body, updated)


def write(path, text):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(text)


def main():
    keys = ["index", "guide", "support", "privacy"]
    for lang in ("en", "zh"):
        for k in keys:
            write(os.path.join(page_path(lang, k), "index.html"), render(lang, k))
    write("style.css", CSS)
    scenes = ", ".join("%s (%s)" % v for k, v in UI.items() if k.startswith("sc_"))
    write("llms.txt", LLMS % {"date": UPDATED, "ver": VERSION, "base": BASE, "scenes": scenes,
                             "store": APP_STORE_URL if APP_STORE_LIVE else "Coming soon"})
    rows = []
    for k in keys:
        for lang in ("en", "zh"):
            rows.append('  <url><loc>%s</loc><xhtml:link rel="alternate" hreflang="en" href="%s"/><xhtml:link rel="alternate" hreflang="zh-Hant" href="%s"/></url>'
                        % (url(lang, k), url("en", k), url("zh", k)))
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
          + "\n".join(rows) + "\n</urlset>\n")
    write("README.md", README)


if __name__ == "__main__":
    main()
