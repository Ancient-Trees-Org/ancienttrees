# Standard flows on phones and the web, and the gaps

Phones and browsers have standard flows for signing in, autofill, links from mail and shared photos, and AllTrails, Airbnb, komoot, Google Maps and Strava use them. This list covers the places where Android, iOS or the website takes its own route instead, found after the Android Google sign-in leak. Nothing here is built. Each change is visible, so each needs the owner's yes.

PostHog numbers are for the last 14 days. Android sends every sign-in step. The iPhone's store build sends almost none: 36 `signin_shown`, 27 `signin_done`, no `signin_step`. The website sends nothing to PostHog. So the counts below are Android's, and the iPhone and website rows say where we are blind.

## Ranked

| # | Gap | Who it costs (14 days) | Worth building |
|---|---|---|---|
| 1 | Android wall: Google's account sheet only opens after a tap | 66 of 487 new Android phones saw the wall and tapped nothing | **yes** |
| 2 | The sign-in mail's link goes through supabase.co, then a custom scheme | every email sign-in on three surfaces (Android: 98 finished, 34 by the link) | **yes** |
| 3 | The website cannot take the code from the mail | anyone who asks on a laptop and reads mail on the phone; not measured | **yes** |
| 4 | Android's and the website's address field carry no autofill hint | about 100 Android people typing an address; 3 `not_an_email`, 5 `different_address` | small, cheap |
| 5 | The website has no Google One Tap prompt | website sign-ins; not measured | maybe later |
| 6 | No "Share to Ancient Trees" from the gallery, on either phone | people adding an older photo; small | no, for now |

### 1. Android: show the Google account sheet when the wall appears

- **What we do**: the wall waits for a tap on Continue with Google, then asks with the button-flow option `GetSignInWithGoogleOption` (android/app/src/main/java/app/ancienttrees/account/GoogleOneTap.kt:76).
- **The standard**: Google's implementation guide describes two requests. First, "Attempt a Google sign-in request" with `GetGoogleIdOption`, which shows the bottom sheet of the phone's accounts. Authorized accounts come first (`setFilterByAuthorizedAccounts(true)`, `setAutoSelectEnabled(true)`), then all accounts on the phone. The button flow is for when "The user dismissed the Credential Manager bottom sheet UI" (developer.android.com/identity/sign-in/credential-manager-siwg-implementation, read 2026-12-13). The guide does not say "on app launch". It says the sheet comes first and the button second. The overview page recommends implementing both.
- **Evidence**: of 487 new Android phones that saw the wall, 393 got in. Of the 94 who did not, 66 never tapped any button, 22 were lost after opening Google, and 7 after the mail was sent. Many of those 22 came before today's account sheet.
- **For us**: the wall stays as it is (ruled 2026-12-13). The sheet rises over it once, with the accounts already on the phone. If the person closes it, the wall's three buttons are still there. With auto-select, someone who reinstalls or gets a new phone is signed in with no tap at all.
- **Rough gain**: if one in three of the people who tap nothing pick their account from a sheet, that is about 10 people a week.

### 2. The sign-in mail's link: our own address, checked by the app

- **What we do**: the send-email hook builds the button as `https://<project>.supabase.co/auth/v1/verify?token=...&redirect_to=ancienttrees://auth-callback` (supabase/functions/send-email/index.ts:276). Supabase spends the token, then redirects to the app's custom scheme. iOS explains why at Account.swift:427: a Universal Link at the end of a redirect is not honoured, so a custom scheme took its place on 2026-10-14. Android does the same (account/Account.kt:146).
- **The standard**: Slack, Notion and Medium put a link to their own domain in the mail. The phone opens that link in the app directly, because it is the link that was tapped, with no redirect in between. Supabase documents this exact template: `{{ .SiteURL }}/auth/confirm?token_hash={{ .TokenHash }}&type=email`, exchanged with `verifyOtp({ token_hash, type })` (supabase.com/docs/guides/auth/auth-email-passwordless, read 2026-12-13). Both apps already claim `/auth` (apple-app-site-association; Android's verified App Link for the whole domain, MainActivity.kt:522).
- **What it fixes**:
  - The tap opens the app with no Safari or Chrome hop and no "Open in app?" question.
  - A link opened on a computer signs the computer's browser in. Today it goes to `ancienttrees://`, which a computer cannot open (Account.swift's own comment calls this "the cost").
  - A mail scanner that opens links ahead of the reader (Outlook, company filters) can no longer spend the one-time token. That is our inference: Supabase's page does not mention it.
- **Evidence**: on Android, 102 people were sent a mail and 95 got in. 64 typed the code and 34 used the link. The link works there but loses ground to the code. On the iPhone there are no numbers. The owner reported it twice: 2026-10-14, "the email sends me to the website, not the app", and 2026-11-27, "koppelt ie niet echt lekker naar de app".
- **Scope**: the hook (one URL), the `/auth` page on the website (verify the hash), and the `/auth` handler on both phones. This is server and app work in one change, so it waits for a build.

### 3. The website takes the code too

- **What we do**: the mail says "Type it in the app". The website's sign-in only waits for the link (site/src/components/SignInPanel.astro:65; lib/signin-js.ts reads tokens from the URL only).
- **The standard**: Slack, Notion and Airbnb on the web show a code field after sending. The code in the mail works wherever you are reading it. Our two apps already do this (iOS SignIn.swift:505, Android SignIn.kt:480).
- **Evidence**: the website sends nothing to PostHog, so this is not measured. The common case is asking on a laptop, opening the mail on the phone, and getting the phone signed in instead.
- **For us**: a field under "Check your email" with `autocomplete="one-time-code"` and `inputmode="numeric"`, eight digits. Same words in all seven languages.

### 4. Autofill hints on the address field

- **Android**: the field sets `KeyboardType.Email` only (ui/SignIn.kt:329). It has no `ContentType.EmailAddress` semantics, so Google's autofill and Samsung Pass offer nothing (developer.android.com/develop/ui/compose/text/autofill). The iPhone sets `.textContentType(.emailAddress)` (SignIn.swift:384).
- **Website**: `autocomplete="email"` sits on the `<form>` (SignInPanel.astro:65), where the HTML standard accepts only on or off. The `<input type="email">` itself carries no token. Move it onto the input.
- **Size**: two lines of code. It saves typing for everyone who chooses email (about 100 on Android in 14 days).

### 5. Google One Tap on the website

Airbnb and Pinterest show Google's own prompt, top right, to anyone already signed in to Google in that browser (Google Identity Services). Our website opens the OAuth redirect after a tap. It is not measured and is the same idea as #1 for the web. Worth it once the website's sign-ins are counted.

### 6. Share a photo into the app

iNaturalist takes a shared photo from the gallery ("Share to iNaturalist"). We accept nothing: Android has no `ACTION_SEND` filter (AndroidManifest.xml), and the iPhone has no share extension. Google Photos usually strips the location when sharing, so the shared photo would arrive without its place. Small gain for real work. Parked.

## Checked and already right

- Sign in with Apple on the iPhone, and Google through ASWebAuthenticationSession: Google's own iOS SDK uses the same session.
- The iPhone's code field takes Mail's autofill (`.oneTimeCode`, SignIn.swift:507).
- Android: in-app review, in-app update, and the predictive back gesture (`enableOnBackInvokedCallback`) are all in place.
- Location asks through the system dialogs on both phones. 97% say yes on Android, 92% on the iPhone.
- The share sheet uses the system's own on both phones and `navigator.share` on the website.
- The camera, the splash screen, and Universal Links and App Links for content pages.
- The iPhone's library picker is `PHPicker`. Android deliberately uses the documents picker instead of the photo picker, because the photo picker strips GPS (GalleryPick.kt, measured 2026-11-18). That decision stays.
- Push messages: there are none yet, so there is no permission timing to get wrong.

## How this was missed, and how to stop it

The pattern behind #1 and #2 is the same: a route chosen where it works on one platform (Safari is signed in to Google; a custom scheme opens the iPhone app) was copied or kept where it does not. Both survived because nobody counted the steps. The iPhone's store build still does not send `signin_step`, and the website sends nothing. Until both count their sign-in steps the way Android does, a leak like 2026-12-13's on those surfaces would go unseen.
