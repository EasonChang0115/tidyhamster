### 1. Provider and scope

Tidy Hamster is provided by individual developer `CHUNGHAO CHANG`, controller/responsible collector for processing whose purposes and means we determine. Address and telephone are not public. Privacy and support: s8710606@gmail.com. The first release is for iPhone only and is not offered in mainland China or the European Union.

Apple/Google stores, system backups and separately enabled iCloud Photos/Google Photos services have their own policies. We remain responsible for SDKs and vendors we choose. **We do not upload photos; this does not mean there is no network activity or personal data processing.**

### 2. No account and local processing

Photo organization needs no registration, login, name, email or password. There is no App account to delete; platforms manage store payment accounts. Voluntary support provides contact details, and checking purchases and Pro access uses a random ID and a device identifier, so use is not necessarily anonymous.

Within your permission, we read photos, thumbnails and necessary information such as media IDs, dimensions, dates and sizes for viewing, similarity/blur/screenshot/document classification, organization and deletion you confirm. Limited access processes only authorized items. Content analysis, image hashes, recognized text and AI results stay on your device. We do not upload them to ourselves or third parties or use them to train our models; the App does not identify the real identities of people in photos. Decisions, scan progress, media references and results reside in local SQLite/App storage.

Reading an original can trigger an operating-system iCloud download using network data. Existing cloud synchronization and system deletion follow your settings and can affect other devices; this is separate from the App uploading photos to an analysis service. Photo permission is not blanket consent to location, contacts, microphone or advertising tracking. We request only necessary permissions. The App does not request location permission or read your current location; a location already saved in a photo is used only for the place-name lookup described in section 3. Change/revoke permission in system settings. Refusal may limit scanning, previews, deletion or organization, without limiting privacy rights.

**Tidying reminders (optional).** Tidying reminders are off by default, and turning them on is your choice. Once on, your phone delivers them at the time you choose. The text is fixed and contains no photos, photo counts or personal information. We do not use remote push notifications, do not obtain a push token, and have no server that knows whether you turned reminders on, which time you chose or whether you opened one. Your reminder choice and time are stored only on your device. You can turn reminders off in the App's Settings at any time, or turn off notifications in your phone's system settings.

**Comparison data after deletion.** To help you avoid deleting every photo in a similar group by accident, the App temporarily keeps a small amount of comparison data about deleted photos on your device, such as image features, aspect ratio, capture time and a photo reference. It does not include the picture, file name or location. This data never leaves your device. Section 6 explains how long it is kept.

**Daily usage records.** The free version shows 3 groups of similar photos and allows 30 photo deletions a day. To count these, the App records the date, time zone, number of deletions and references to the photos involved on your device. These records are not sent to us. Section 6 explains how long they are kept.

### 3. Data that may leave the device

We do not send your photos, thumbnails, recognized text or analysis results off your device. The following data does leave it.

**Purchases and subscriptions.** We use RevenueCat to confirm purchases and Pro access. The App connects to RevenueCat when it opens and while you use it, even on the free version. It sends a randomly generated anonymous ID, a device identifier (IDFV), purchase and subscription records, device model, system and App versions, language and store region. RevenueCat also derives your country from your IP address. This information is used to provide and restore Pro, prevent fraud and measure revenue. It is not used for ad tracking and does not include your photos.

Your last confirmed subscription status is stored on your device so that Pro also works offline. Monthly and annual subscriptions work offline for up to 72 hours and never past their expiry date. A lifetime purchase confirmed by the store keeps working offline; access is withdrawn only after the App connects and confirms that the store has refunded or revoked it.

**Photo locations.** When you open Photo info for a photo that contains a location, the App sends that photo's coordinates to Apple's geocoding service to show a place name. We do not receive or store the coordinates, and the place name is kept only in the App's temporary memory. If you do not open Photo info, no lookup is made. Apple handles the request under the [Apple Privacy Policy](https://www.apple.com/legal/privacy/).

| Recipient/category | Data and purpose | Status/necessity |
|---|---|---|
| Apple/Google payment services and RevenueCat | Product, price/currency, transaction ID, receipt/purchase token, purchase history, trial/expiry/renewal/entitlement status, anonymous ID, device identifier and the App/device information above; validation, Pro access, fraud prevention and revenue reporting | Stores take payment, we receive no full card number. Checking Pro access, purchase and restoration need connectivity; free organization requires no registration |
| Apple geocoding service | Coordinates of the photo whose Photo info you open; showing a place name | Only when the photo contains a location; nothing is sent if you do not open Photo info |
| Voluntary support/support provider | Email, optional name, correspondence, order reference and necessary diagnostics; support, refunds and rights requests | Voluntary; provider/region Google Gmail; handled by us in Taiwan and by Google globally. Do not send original photos, passwords, card details or unnecessary sensitive information |

Network recipients process IP addresses. Logging, approximate-location derivation and retention follow provider arrangements: Providers may process IP addresses, network logs and derived information under their own privacy/retention policies; we do not add IP-location analytics. We do not require GPS/precise location for organization. Providers may derive approximate location from IP addresses under their policies.

We use no IDFA/advertising ID for advertising tracking, sell no personal information, share none for cross-context behavioral advertising and supply no data brokers. [RevenueCat data information](https://www.revenuecat.com/docs/platform-resources/apple-platform-resources/apple-app-privacy).

GitHub Pages hosts our public policy website. GitHub may process IP addresses and network requests under its [privacy statement](https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement). We add no website analytics, advertising tracking or external font service. Provider policies: [Apple](https://www.apple.com/legal/privacy/), [Google](https://policies.google.com/privacy), [RevenueCat](https://www.revenuecat.com/privacy).

### 4. Legal bases, consent and controls

The App contains no usage-statistics or crash-diagnostics tools and collects no such data. If we ever want to add one, we will first update this policy and obtain your separate explicit consent for each purpose. It would be off by default, and refusing or withdrawing at any time would not affect organization or purchased access. Photo permission, purchasing and accepting terms do not replace this consent.

AI provides reviewable organization suggestions, with deletion confirmed by you; it makes no solely automated decisions about you with legal or similarly significant effects.

### 5. Recipients, transfers and security

Recipients are vendors/payment platforms necessary for stated purposes and parties required by law or necessary to protect lawful rights. Platforms may act as independent controllers for their own payment/account purposes; processor roles depend on contracts and actual purposes. Our processors must follow instructions and appropriate safeguards; we do not provide them with your photos.

Processing countries, provider roles and hosts: We handle support and rights requests in Taiwan. Google Gmail provides email; Apple/Google process store transactions, Apple also handles photo place-name lookups, and RevenueCat assists validation/restoration. Providers may process in the US and other global locations under their policies and service arrangements. 

We use reasonable minimization, access controls, transmission safeguards and vendor oversight without promising zero risk. Protect your device and system accounts. We investigate, remedy and notify incidents as required by law.

### 6. Retention and deletion

| Data | Retention/deletion approach |
|---|---|
| Original photos | Not stored on our servers; managed by your system library/cloud settings. App Trash is a pending-deletion marker, not a backup or fixed 30-day retention service |
| Local decisions/AI/scans/settings | Used locally for ongoing organization. “Clear local tidying data” removes organization records, not originals; it also turns reminders off and cancels scheduled notifications. Uninstalling normally removes private App data; backups/restores can retain copies managed through your system. We cannot promise all backups are erased |
| Comparison data after deletion | Kept only on your device and removed when no longer needed, usually after about 30 days at most, the next time the App updates its records. With limited photo access, it may stay until the App can check the remaining photos. After that, only references to photos still in your library that need a warning are kept. “Clear local tidying data” also removes it; if a deletion is still being confirmed, it stays until the check is finished |
| Daily usage records | Kept only on your device. Daily records for similar photos cover the last 30 days of use; deletion counts stay until you remove the App. “Clear local tidying data” does not remove either; system backups may keep separate copies |
| Purchases/RevenueCat | Necessary for access/restoration, accounting/tax obligations, fraud prevention and disputes: Retained as needed to provide/restore access and meet legal obligations; provider records follow their policies; explain lawful retention preventing immediate deletion |
| Support/rights requests | Necessary support/dispute/compliance period 1 year after case closure, extended only as necessary for disputes or legal obligations; then delete or irreversibly anonymize, with justified legal holds |

Uninstalling, clearing local data, cancelling subscriptions and deleting server records are separate actions. Removing the App does not cancel billing or erase store transactions. Legal retention, no-longer-identifiable data and your backups are handled according to law and each party's control.

### 7. Your rights

Email `s8710606@gmail.com` for applicable access/copies, correction, deletion, stopping/restricting processing, portability, objection and withdrawal rights. We require only reasonably necessary verification. Available SDK/order references may help without an account; we do not require registration, an entire photo library or passwords, or collect unnecessary extra data to identify you. Local records may be manageable only on your device; we explain available steps. Having no account does not prevent SDK/support deletion requests. Lawful retention/refusal comes with reasons and remedies.

Our support response target is within 3 business days; it does not replace statutory deadlines for substantive handling of rights requests.

Taiwan rights follow Article 3 and related Personal Data Protection Act requirements without advance waiver. 

Where CCPA/CPRA applies, California rights include knowing, correcting, deleting, legally opting out of sale/sharing and limiting certain sensitive-information uses, including through authorized agents. No discrimination for exercising rights. Applicable California requests normally receive a substantive response within 45 days, with notice of lawful extensions.

CCPA applicability follows operations and thresholds, not a small-business claim. Below thresholds, we assist according to data held and practical ability. We do not sell or share personal information for cross-context advertising; any change requires prior notice and applicable opt-out/GPC support.

### 8. Children and updates

The default store content rating is 4+ (subject to each store’s questionnaire); it does not establish privacy consent or contractual capacity. People of any age may use the App. Paid purchases by minors require parental or guardian consent and are subject to App Store/Google Play parental controls and family-sharing settings. We do not intentionally collect unnecessary personal data about children. If collection fails applicable age/parental-consent rules, we stop, delete or take required action; notify the privacy address. 

Material changes are communicated in the App or appropriately, with new dates and earlier versions at `{{SITE}}/versions/`. New consent-requiring purposes need fresh consent; continued use is not blanket agreement. See the [Terms](terms-of-service.md) and [Refund Policy](refund-policy.md) for purchases.
