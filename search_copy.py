"""Titles, descriptions, questions and answers written separately for each language.

Every fact here must match the App (photo-cleaner master and docs) and the prices in site_copy.py.
The App is not on the App Store yet: never write that it can be downloaded now, and never add
ratings, reviews, download counts or awards.
"""

# (title, description) for each page. Written per language, not translated line by line.
META = {
'zh-hant': {
    'index': ('糰糰整理：整理 iPhone 相似、模糊照片和截圖', 'iPhone 相簿整理 App，照片不上傳、不用帳號。糰糰先找出相似、模糊的照片和截圖，留下或刪除由你決定。即將在 App Store 上架。'),
    'support': ('糰糰整理客服：恢復購買、取消訂閱、照片救回', '換手機怎麼恢復 Pro、訂閱在哪裡取消、刪掉的照片去了哪裡？常見問題和聯絡信箱都在這一頁。'),
    'terms': ('使用條款｜糰糰整理', '使用糰糰整理前請先看看：照片刪除的責任、AI 建議的限制、免費版與 Pro 訂閱的規則，以及適用法律。'),
    'privacy': ('隱私權政策：照片留在手機上｜糰糰整理', '糰糰整理不上傳照片、縮圖或辨識出的文字。這份政策說明 App 在手機上讀取什麼、購買時會用到哪些資料，以及你的權利。'),
    'refund': ('退費與取消訂閱說明｜糰糰整理', '月方案、年方案和終身買斷要怎麼取消、怎麼向 Apple 申請退款？這裡列出步驟、試用期注意事項和聯絡方式。'),
    'accessibility': ('無障礙聲明｜糰糰整理', '糰糰整理的無障礙目標、目前還沒完整測試的項目，以及遇到使用障礙時怎麼告訴我們。'),
},
'zh-hans': {
    'index': ('团团整理：清理 iPhone 里的相似照片、模糊照片和截图', '相册越来越乱？团团整理在 iPhone 本机找出相似、模糊的照片和截图，不上传，也不用注册。留哪张、删哪张，你说了算。即将上架 App Store。'),
    'support': ('团团整理帮助：恢复购买、取消订阅、找回照片', '换了新 iPhone 如何恢复 Pro？订阅怎么取消？误删的照片还在吗？在这里查看解答，或发邮件联系我们。'),
    'terms': ('使用条款｜团团整理', '团团整理的使用规则：删除照片前要知道的事、AI 建议的局限、免费版与 Pro 的付费约定和适用法律。'),
    'privacy': ('隐私政策：照片不离开手机｜团团整理', '照片、缩略图和识别出的文字都不会上传。本政策说明团团整理在本机处理哪些内容、购买时涉及哪些信息，以及如何行使你的权利。'),
    'refund': ('退款与取消订阅｜团团整理', '想取消月付、年付方案，或为终身买断申请退款？查看 Apple 的办理入口、免费试用的取消时限和我们的联系邮箱。'),
    'accessibility': ('无障碍声明｜团团整理', '了解团团整理的无障碍目标、尚未完整测试的项目，以及如何向我们反馈使用障碍。'),
},
'en': {
    'index': ('Tidy Hamster: clean up similar and blurry iPhone photos', 'An iPhone photo cleaner that works on your phone. It finds similar shots, blurry photos and old screenshots, and you decide what goes. No uploads, no account. Coming soon.'),
    'support': ('Tidy Hamster support: purchases, subscriptions, deleted photos', 'Restore Pro on a new iPhone, cancel a subscription, or find out where a deleted photo went. Answers to common questions and our email address.'),
    'terms': ('Terms of Service | Tidy Hamster', 'The rules for using Tidy Hamster: what deleting a photo means, the limits of AI suggestions, and how the free plan, subscriptions and lifetime purchase work.'),
    'privacy': ('Privacy Policy: your photos stay on your phone | Tidy Hamster', 'Tidy Hamster never uploads your photos, thumbnails or recognized text. See what the App reads on your device, what a purchase involves and the rights you have.'),
    'refund': ('Refunds and cancellations | Tidy Hamster', 'How to cancel a monthly or yearly plan, when to cancel a free trial, and how to ask Apple for a refund on a subscription or lifetime purchase.'),
    'accessibility': ('Accessibility Statement | Tidy Hamster', 'Our accessibility goals for Tidy Hamster, what has not been fully tested yet and how to tell us about a barrier.'),
},
'ja': {
    'index': ('Tidy Hamster｜iPhone の似ている写真・ぼやけた写真・スクショを整理', '写真をアップロードせず、iPhone の中だけで整理できるアプリです。似ている写真やぼやけた写真、不要なスクショを見つけて、残すかどうかはあなたが決めます。App Store で近日公開。'),
    'support': ('サポート：購入の復元・解約・消した写真｜Tidy Hamster', '機種変更後に Pro を復元する方法、サブスクリプションの解約手順、削除した写真の行き先など、よくあるご質問と連絡先をまとめています。'),
    'terms': ('利用規約｜Tidy Hamster', '写真の削除に関する注意、AI の提案の限界、無料プランと Pro の料金ルールなど、Tidy Hamster をお使いになる前に確認していただきたい内容です。'),
    'privacy': ('プライバシーポリシー：写真は端末の中だけに｜Tidy Hamster', '写真、サムネイル、読み取った文字を当方がアップロードすることはありません。端末内で扱う情報、購入時に必要な情報、お客様の権利について説明します。'),
    'refund': ('返金と解約について｜Tidy Hamster', '月額・年額プランの解約方法、無料体験の解約期限、買い切りを含む Apple への返金申請の手順をご案内します。'),
    'accessibility': ('アクセシビリティ声明｜Tidy Hamster', 'Tidy Hamster のアクセシビリティの目標、まだ十分に確認できていない項目、お困りのときの連絡方法をお知らせします。'),
},
'ko': {
    'index': ('Tidy Hamster: iPhone 비슷한 사진·흐릿한 사진·스크린샷 정리', '사진을 업로드하지 않고 iPhone 안에서 정리하는 앱입니다. 비슷한 사진과 흐릿한 사진, 오래된 스크린샷을 찾아 드리고 삭제는 직접 결정합니다. App Store 출시 예정.'),
    'support': ('고객 지원: 구매 복원, 구독 취소, 삭제한 사진 | Tidy Hamster', '새 iPhone에서 Pro를 복원하는 방법, 구독 취소 순서, 삭제한 사진을 찾는 곳까지 자주 묻는 질문과 문의 이메일을 확인하세요.'),
    'terms': ('이용약관 | Tidy Hamster', '사진 삭제 시 알아둘 점, AI 제안의 한계, 무료 플랜과 Pro 결제 조건 등 Tidy Hamster 이용 규칙을 안내합니다.'),
    'privacy': ('개인정보 처리방침: 사진은 휴대폰 안에 | Tidy Hamster', '사진, 썸네일, 인식한 텍스트를 업로드하지 않습니다. 기기에서 처리하는 정보와 구매 시 필요한 정보, 이용자의 권리를 설명합니다.'),
    'refund': ('환불 및 구독 취소 안내 | Tidy Hamster', '월간·연간 구독을 취소하는 방법, 무료 체험 취소 기한, 평생 이용 상품을 포함한 Apple 환불 신청 절차를 알려 드립니다.'),
    'accessibility': ('접근성 안내 | Tidy Hamster', 'Tidy Hamster의 접근성 목표, 아직 충분히 시험하지 못한 항목, 불편을 알려 주시는 방법을 안내합니다.'),
},
}

# Short line on the share picture.
SHARE = {
    'zh-hant': ('糰糰整理', '相似的留一張，\n相簿慢慢變乾淨', '照片不上傳　iPhone 版即將上架'),
    'zh-hans': ('团团整理', '相似的留一张，\n相册慢慢变清爽', '照片不上传　iPhone 版即将上架'),
    'en': ('Tidy Hamster', 'Keep the best shot.\nClear the rest.', 'Nothing is uploaded. Coming soon.'),
    'ja': ('Tidy Hamster', '似ている写真は\nいちばんの1枚だけ', '写真はアップロードしません　近日公開'),
    'ko': ('Tidy Hamster', '비슷한 사진은\n가장 좋은 한 장만', '사진은 iPhone 안에만. 출시 예정'),
}

# Text for the animated picture and its button.
HERO = {
    'zh-hant': dict(alt='插圖：散亂的照片正在一支大手機上整理。三張相似的帆船照片排在一起，最清楚的一張打了勾；拿著放大鏡的倉鼠糰糰站在旁邊，前面是放多餘照片的盒子。', pause='暫停動畫', play='繼續播放', replay='再看一次'),
    'zh-hans': dict(alt='插画：散乱的照片正在一部大手机上整理。三张相似的帆船照片排在一起，最清楚的一张打了勾；拿着放大镜的仓鼠团团站在旁边，前面是放多余照片的盒子。', pause='暂停动画', play='继续播放', replay='再看一次'),
    'en': dict(alt='Illustration: scattered photos being sorted on a large phone. Three similar sailboat photos sit side by side and the clearest has a check mark. Tuan Tuan the hamster watches with a magnifying glass, next to a box for the extras.', pause='Pause animation', play='Resume animation', replay='Watch again'),
    'ja': dict(alt='イラスト：散らばった写真を大きなスマホの上で整理しているところ。似たヨットの写真が 3 枚並び、いちばんはっきりした 1 枚にチェックが付いています。横では虫めがねを持ったハムスターのダンダンが見守り、手前には不要な写真を入れる箱があります。', pause='アニメを一時停止', play='アニメを再開', replay='もう一度見る'),
    'ko': dict(alt='일러스트: 흩어진 사진을 큰 휴대폰 위에서 정리하는 모습. 비슷한 돛단배 사진 세 장이 나란히 있고 가장 선명한 한 장에 체크 표시가 있습니다. 옆에는 돋보기를 든 햄스터 단단이 있고 앞에는 남는 사진을 담는 상자가 있습니다.', pause='애니메이션 일시정지', play='애니메이션 계속', replay='다시 보기'),
}

# (question, direct answer, detail). The same text is shown on the page and used in the structured data.
FAQ = {
'zh-hant': [
    ('糰糰整理是做什麼的？', '糰糰整理（Tidy Hamster）是 iPhone 的相簿整理 App。它會找出相似、模糊的照片和截圖，由你決定留下或刪除。', '你可以一張一張滑動決定，也可以從分好的類別開始看。掃描在 App 開著時進行，離開會暫停，回來再接著做。'),
    ('照片會上傳嗎？', '不會。照片、縮圖、辨識出的文字和分析結果都留在你的手機上，也不會拿去訓練模型。', '不需要註冊帳號。購買和 Pro 資格由 App Store 與 RevenueCat 處理，需要連線，但不會傳送照片。如果你自己開啟了 iCloud 照片，同步由 iOS 依你的設定處理；原檔不在手機上時，看照片可能會由 iOS 從 iCloud 下載。打開照片資訊時，iOS 會用照片裡的拍攝座標向 Apple 查地名。'),
    ('刪錯照片救得回來嗎？', '確認刪除前都可以反悔；確認之後，通常還能在 iPhone「照片」的「最近刪除」裡復原。', '要刪的照片會先放進 App 垃圾桶，這時照片還在相簿裡，隨時能取消。確認後由 iOS 刪除，一般會在「最近刪除」保留 30 天，實際依系統規則而定。App 本身不是備份，重要的照片請先備份。'),
    ('App 會自己刪照片嗎？', '不會。糰糰只提供建議，每一次刪除都要由你確認。', '你在 App 裡確認之後，iOS 也會再問一次，同意了才會從相簿刪除。'),
    ('免費版可以用哪些功能？', '每種整理功能都能用，每天可以看 3 組相似照片、從相簿刪除 30 張照片。', '滑動整理、相似照片、模糊照片、截圖和臨時用途共用這 30 張。看照片、保留、收藏、稍後再看和放進 App 垃圾桶都不扣刪除額度，只有確認從相簿刪除才會計入。隔天會重新計算。'),
    ('Pro 要多少錢？', '台灣參考價為每月 NT$60、每年 NT$300，或一次付清 NT$590 終身使用。基準價格是 US$1.99、US$9.99 和 US$19.99。', 'Pro 的相似照片組數和刪除張數都不限。年方案提供符合資格的人 7 天免費試用，月方案和終身買斷沒有試用。實際金額以 App Store 結帳畫面為準。'),
    ('支援哪些手機？Android 可以用嗎？', '第一個版本支援 iOS 15.5 以上的 iPhone。Android 版之後才會推出。', 'App 介面有繁體中文、簡體中文、英文、日文和韓文。正式的系統需求以上架後的 App Store 頁面為準。'),
    ('現在可以下載了嗎？', '還不行，糰糰整理即將在 App Store 上架。', '第一波上架不包含歐盟地區。上架後，這個頁面會放上下載連結。'),
    ('換手機了，Pro 怎麼辦？', '用原本購買的 Apple 帳號登入，在 App 的「我的 → 設定 → 恢復購買」就能恢復，不用再買一次。', ''),
    ('要怎麼取消訂閱？', '在 iPhone 的「設定 → 你的名字 → 訂閱項目」選擇糰糰整理並取消。', '只刪除 App 不會取消訂閱。免費試用請在到期至少 24 小時前取消。'),
],
'zh-hans': [
    ('团团整理是什么 App？', '团团整理（Tidy Hamster）是一款 iPhone 相册清理 App，帮你找出相似照片、模糊照片和截图，留还是删由你决定。', '可以一张张滑动处理，也可以直接从分类开始。扫描在 App 打开时进行，离开后暂停，回来会继续。'),
    ('照片会上传到服务器吗？', '不会。照片、缩略图、识别出的文字和分析结果都只在你的手机上，也不会用来训练模型。', '使用时不用注册账号。购买和 Pro 资格由 App Store 与 RevenueCat 处理，需要联网，但不会发送照片。如果你自己打开了 iCloud 照片，同步由 iOS 按你的设置进行；原图不在手机上时，看照片可能会由 iOS 从 iCloud 下载。打开照片信息时，iOS 会用照片里的拍摄坐标向 Apple 查询地名。'),
    ('误删的照片能找回吗？', '确认删除之前随时可以取消；确认之后，通常还能在 iPhone“照片”的“最近删除”里恢复。', '要删的照片会先进入 App 回收站，这时它们仍在相册里。确认后由 iOS 删除，一般在“最近删除”中保留 30 天，具体以系统规则为准。App 不提供备份，重要照片请提前备份。'),
    ('它会自动删除照片吗？', '不会。团团只给建议，每次删除都需要你确认。', '你在 App 里确认后，iOS 还会再询问一次，同意后照片才会从相册删除。'),
    ('免费版能用什么？', '每种整理功能都能用，每天可以看 3 组相似照片、从相册删除 30 张照片。', '滑动整理、相似照片、模糊照片、截图和临时用途共用这 30 张删除额度。浏览、保留、收藏、稍后再看，以及放进 App 回收站都不占额度，只有确认从相册删除才计算，第二天重新计算。'),
    ('Pro 怎么收费？', '每月 US$1.99、每年 US$9.99，或一次支付 US$19.99 终身使用。', 'Pro 不限制相似照片组数和删除数量。年付方案为符合条件的用户提供 7 天免费试用，月付方案和终身买断没有试用。实际价格和币种以 App Store 结账界面为准。'),
    ('支持哪些手机？有 Android 版吗？', '首个版本支持 iOS 15.5 及以上的 iPhone，Android 版会在之后推出。', 'App 界面提供简体中文、繁体中文、英文、日文和韩文。正式的系统要求以上架后的 App Store 页面为准。'),
    ('现在能下载吗？', '暂时还不能，团团整理即将在 App Store 上架。', '首批上架不包括欧盟地区。上架后，本页会提供下载链接。'),
    ('换了手机，Pro 还在吗？', '还在。用购买时的 Apple 账户登录，在 App 的“我的 → 设置 → 恢复购买”中恢复即可，不用重新购买。', ''),
    ('订阅在哪里取消？', '打开 iPhone 的“设置 → 你的名字 → 订阅”，选择团团整理并取消。', '仅卸载 App 不会取消订阅。免费试用请至少在到期前 24 小时取消。'),
],
'en': [
    ('What does Tidy Hamster do?', 'Tidy Hamster is a photo cleaner for iPhone. It finds similar shots, blurry photos and screenshots, and you decide what to keep or delete.', 'Swipe through photos one at a time, or start with a group the App has found. It scans while the App is open, pauses when you leave and picks up when you come back.'),
    ('Does Tidy Hamster upload my photos?', 'No. Your photos, thumbnails, recognized text and analysis results stay on your phone, and they are never used to train a model.', 'You don’t need an account. The App Store and RevenueCat handle purchases and Pro access, which needs a connection but never sends photos. If you have turned on iCloud Photos yourself, iOS syncs your library under your own settings. When an original isn’t on your phone, iOS may download it from iCloud as you view it. If you open a photo’s info, iOS sends the coordinates saved in it to Apple to look up the place name.'),
    ('Can I get a photo back if I delete it by mistake?', 'Yes, at any time before you confirm. After that, you can usually recover it from Recently Deleted in the iPhone Photos app.', 'Photos you choose to delete wait in the App trash and are still in your library. Once you confirm, iOS deletes them and normally keeps them in Recently Deleted for 30 days, under its own rules. The App is not a backup, so back up photos that matter.'),
    ('Will it delete photos on its own?', 'No. The App only makes suggestions, and nothing is deleted until you confirm.', 'After you confirm in the App, iOS asks you once more before removing anything from your library.'),
    ('What do I get for free?', 'You can use every tidying feature, with 3 groups of similar photos and 30 photo deletions a day.', 'Swiping, similar photos, blurry photos, screenshots and temporary photos all share those 30 deletions. Looking, keeping, favoriting, saving for later and moving photos to the App trash don’t use up deletions. Only a confirmed deletion from your library does, and both limits start over the next day.'),
    ('How much does Pro cost?', 'Pro is US$1.99 a month, US$9.99 a year or US$19.99 once for lifetime access.', 'Pro removes both daily limits: similar photo groups and deletions. The yearly plan has a 7-day free trial for eligible users; the monthly plan and lifetime purchase do not. The App Store checkout shows the final price in your currency.'),
    ('Which phones does it work on? Is there an Android version?', 'The first release is for iPhones with iOS 15.5 or later. An Android version will come later.', 'The App is available in English, Traditional Chinese, Simplified Chinese, Japanese and Korean. The App Store page will list the final requirements at launch.'),
    ('Can I download it now?', 'Not yet. Tidy Hamster is coming soon to the App Store.', 'The first launch does not include the European Union. This page will link to the download once it is out.'),
    ('I got a new iPhone. Do I need to buy Pro again?', 'No. Sign in with the Apple Account you purchased with and choose Me → Settings → Restore purchases in the App.', ''),
    ('How do I cancel my subscription?', 'On your iPhone, open Settings → your name → Subscriptions, choose Tidy Hamster and cancel.', 'Deleting the App does not cancel a subscription. Cancel a free trial at least 24 hours before it ends.'),
],
'ja': [
    ('Tidy Hamster はどんなアプリですか？', 'iPhone の写真を整理するアプリです。似ている写真、ぼやけた写真、スクリーンショットを見つけ、残すか削除するかはご自身で決められます。', '1 枚ずつスワイプしても、見つかったグループから始めてもかまいません。スキャンはアプリを開いている間に進み、離れると止まり、戻ると続きから再開します。'),
    ('写真はアップロードされますか？', 'いいえ。写真、サムネイル、読み取った文字、分析結果はスマホの中に残り、モデルの学習にも使いません。', 'アカウント登録は不要です。購入と Pro の確認は App Store と RevenueCat が行い、通信が必要ですが、写真は送りません。ご自身で iCloud 写真をオンにしている場合の同期は iOS が設定どおりに行います。元の写真が端末にないときは、表示の際に iOS が iCloud からダウンロードすることがあります。写真の情報を開くと、写真に記録された撮影場所の座標を iOS が Apple に送り、地名を調べます。'),
    ('間違えて削除した写真は戻せますか？', '削除を確定するまではいつでも取り消せます。確定した後も、通常は iPhone の「写真」にある「最近削除した項目」から戻せます。', '削除する写真はまずアプリ内のゴミ箱に入り、この時点ではまだアルバムに残っています。確定すると iOS が削除し、通常は「最近削除した項目」に 30 日間残ります（システムのルールに従います）。アプリはバックアップではないため、大切な写真は事前にバックアップしてください。'),
    ('写真が勝手に削除されることはありますか？', 'ありません。アプリは提案するだけで、削除には毎回あなたの確認が必要です。', 'アプリで確定した後、iOS からももう一度確認があります。許可してはじめてアルバムから削除されます。'),
    ('無料でどこまで使えますか？', 'どの整理機能も使えます。似ている写真は 1 日 3 グループ、アルバムからの削除は 1 日 30 枚までです。', 'この 30 枚は、スワイプ整理、似ている写真、ぼやけた写真、スクリーンショット、一時的な写真で共通です。見る、残す、お気に入り、あとで見る、アプリ内のゴミ箱に入れる操作では削除枠は減りません。アルバムからの削除を確定した枚数だけを数え、翌日にはどちらの上限も元に戻ります。'),
    ('Pro の料金はいくらですか？', '月額 US$1.99、年額 US$9.99、または US$19.99 の買い切りです。', 'Pro では、似ている写真のグループ数と削除枚数の上限がなくなります。年額プランには、対象の方向けに 7 日間の無料体験があります。月額と買い切りに無料体験はありません。実際の価格と通貨は App Store の購入画面でご確認ください。'),
    ('対応機種は？Android でも使えますか？', '最初のバージョンは iOS 15.5 以降の iPhone に対応します。Android 版は後日提供する予定です。', 'アプリは日本語、英語、繁体字中国語、簡体字中国語、韓国語で使えます。正式な動作条件は公開後の App Store のページでご確認ください。'),
    ('もうダウンロードできますか？', 'まだできません。App Store で近日公開予定です。', '最初の公開では EU 地域は対象外です。公開後、このページにダウンロード先を掲載します。'),
    ('機種変更したら Pro は買い直しですか？', '買い直しは不要です。購入時の Apple アカウントでサインインし、アプリの「マイページ → 設定 → 購入を復元」を選んでください。', ''),
    ('サブスクリプションの解約方法は？', 'iPhone の「設定 → 自分の名前 → サブスクリプション」で Tidy Hamster を選び、解約してください。', 'アプリを削除しただけでは解約になりません。無料体験は終了の 24 時間以上前に解約してください。'),
],
'ko': [
    ('Tidy Hamster는 어떤 앱인가요?', 'iPhone 사진을 정리하는 앱입니다. 비슷한 사진, 흐릿한 사진, 스크린샷을 찾아 드리고 남길지 지울지는 직접 정합니다.', '한 장씩 스와이프하거나 앱이 찾은 묶음부터 시작할 수 있습니다. 스캔은 앱을 열어 둔 동안 진행되며, 앱을 나가면 멈췄다가 돌아오면 이어집니다.'),
    ('사진이 서버로 업로드되나요?', '아니요. 사진, 썸네일, 인식한 텍스트, 분석 결과는 모두 휴대폰 안에 남으며 모델 학습에도 쓰지 않습니다.', '계정을 만들 필요가 없습니다. 구매와 Pro 자격 확인은 App Store와 RevenueCat이 처리하며 인터넷이 필요하지만 사진은 보내지 않습니다. iCloud 사진을 직접 켜 두었다면 동기화는 iOS가 설정에 따라 처리합니다. 원본이 휴대폰에 없으면 사진을 볼 때 iOS가 iCloud에서 내려받을 수 있습니다. 사진 정보를 열면 iOS가 사진에 저장된 촬영 좌표를 Apple에 보내 지명을 찾습니다.'),
    ('실수로 지운 사진을 되살릴 수 있나요?', '삭제를 확인하기 전에는 언제든 취소할 수 있습니다. 확인한 뒤에도 보통 iPhone 사진 앱의 ‘최근 삭제된 항목’에서 복구할 수 있습니다.', '지울 사진은 먼저 앱 휴지통에 들어가며 이때는 아직 앨범에 남아 있습니다. 확인하면 iOS가 삭제하고, 보통 30일 동안 ‘최근 삭제된 항목’에 보관합니다(시스템 규칙에 따름). 앱은 백업 서비스가 아니니 중요한 사진은 미리 백업하세요.'),
    ('앱이 사진을 마음대로 지우지는 않나요?', '지우지 않습니다. 앱은 제안만 하고, 삭제할 때마다 직접 확인해야 합니다.', '앱에서 확인하면 iOS가 한 번 더 묻습니다. 허용해야 앨범에서 삭제됩니다.'),
    ('무료로 무엇을 쓸 수 있나요?', '모든 정리 기능을 쓸 수 있고, 하루에 비슷한 사진 3묶음을 보고 사진 30장을 앨범에서 삭제할 수 있습니다.', '스와이프 정리, 비슷한 사진, 흐릿한 사진, 스크린샷, 임시 사진이 이 30장을 함께 사용합니다. 사진 보기, 남기기, 즐겨찾기, 나중에 보기, 앱 휴지통에 넣기는 삭제 횟수를 쓰지 않습니다. 앨범에서 삭제를 확인한 사진만 세며, 두 한도 모두 다음 날 다시 시작됩니다.'),
    ('Pro 가격은 얼마인가요?', '월 US$1.99, 연 US$9.99, 또는 한 번 결제하는 평생 이용 US$19.99입니다.', 'Pro는 비슷한 사진 묶음 수와 삭제 장수에 모두 제한이 없습니다. 연간 플랜은 대상자에게 7일 무료 체험을 제공하며, 월간 플랜과 평생 이용에는 체험이 없습니다. 실제 가격과 통화는 App Store 결제 화면에서 확인하세요.'),
    ('어떤 휴대폰에서 쓸 수 있나요? Android도 되나요?', '첫 버전은 iOS 15.5 이상의 iPhone을 지원합니다. Android 버전은 나중에 나올 예정입니다.', '앱은 한국어, 영어, 일본어, 중국어 번체와 간체를 지원합니다. 정확한 시스템 요구 사항은 출시 후 App Store 페이지에서 확인하세요.'),
    ('지금 다운로드할 수 있나요?', '아직은 아닙니다. App Store 출시를 준비하고 있습니다.', '첫 출시 지역에 유럽 연합은 포함되지 않습니다. 출시되면 이 페이지에 다운로드 링크를 올리겠습니다.'),
    ('휴대폰을 바꾸면 Pro를 다시 사야 하나요?', '아니요. 구매한 Apple 계정으로 로그인한 뒤 앱의 ‘마이 → 설정 → 구매를 복원해요’를 선택하세요.', ''),
    ('구독은 어떻게 취소하나요?', 'iPhone의 설정 → 사용자 이름 → 구독에서 Tidy Hamster를 선택해 취소하세요.', '앱을 삭제해도 구독은 취소되지 않습니다. 무료 체험은 끝나기 최소 24시간 전에 취소하세요.'),
],
}
