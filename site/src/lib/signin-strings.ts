// The sign-in dialog, in the languages we publish content in.
//
// Why this exists. SignInModal.astro carried its copy in a ternary,
// `const T = es ? {...} : {...}`, written during the one-city Spanish test in
// August. When the rollout went to seven languages a `lang` prop was bolted
// onto it and the copy was never widened, so `lang === "es"` took the Spanish
// branch and everything else took the English one. The dialog renders on all
// 31 translated city and tree pages, so a German, Japanese, Italian, Dutch,
// French or Portuguese reader who tapped a heart met an English dialog,
// including the sentence saying what personal data we hold.
//
// It is the same fault ui-strings.ts was written for the day before, one
// component further in, and it is fixed the same way: a Record typed by Lang,
// so a language missing from this table stops the build instead of shipping
// English to somebody who cannot read it.
//
// The copy follows PRODUCT_COPY.md rather than TONE_OF_VOICE.md: these are the
// twenty words somebody reads while holding the thing, so the reader is the
// subject, the sentence says what they can do, and we name ourselves where we
// act. Japanese is polite (です・ます), as i18n.ts and the apps are.
//
// Two strings carry weight and must say the same thing in every language.
// `fine` is our statement of what personal data we hold: the email address,
// the trees you save, the trees you photograph, and that continuing means
// agreeing to the Terms and the Privacy notice. It is never softened,
// shortened or turned into reassurance, and both anchors stay. The step after
// Send says to tap the magic link in the mail, as the mail and both apps do; the code
// under it is the spare (Hidde, 2026-12-30).
import type { Lang } from "./ui-strings";

export interface SignInStrings {
  /** The generic heading, when no tree is named. */
  title: string;
  /** The generic subtitle. */
  sub: string;
  /** The subtitle when a tree is named. %s is the tree's name; put it where
   *  the grammar of the language wants it. */
  subNamed: string;
  /** The heading when the dialog opens from a vote, correction or report. */
  titleFeedback: string;
  titleExpired: string;
  subExpired: string;
  subFeedback: string;
  /** The heading when the dialog opens BY ITSELF on the contribute flow, which
   *  it does for anybody not signed in (2026-09-24). It has to say what the
   *  person came to do, because they did not press anything to get here. */
  titleContribute: string;
  subContribute: string;
  /** The heading and line when the dialog opens from the ambassador seat
   *  (2026-10-08): "have your say" was the vote's wording and named nothing
   *  the person had pressed. */
  titleAmbassador: string;
  subAmbassador: string;
  /** The heading and line when the dialog opens from Follow on somebody's
   *  profile (2026-10-28). %s is their name. */
  titleFollow: string;
  subFollow: string;
  /** An example address, in the local convention. */
  placeholder: string;
  send: string;
  google: string;
  /** Apple's own wording, in Apple's own localisation of it. It renders only
   *  where APPLE_SIGNIN is on, and it is filled in every language regardless,
   *  so the day that flag flips no reader meets an English button. */
  apple: string;
  /** The headline a PHONE gets, where continuing in the app is the offer.
   *  AllTrails' own sheet: "AllTrails werkt beter in de app". */
  appTitle: string;
  /** Their "Ga verder in de app": the loud button on a phone. */
  openApp: string;
  /** Their "Verdergaan met e-mail": a BUTTON on the second screen, not a
   *  field. The field only appears once somebody has asked for it. */
  emailBtn: string;
  /** The grey button that reveals the typed route, AllTrails' "Meer opties".
   *  It hides the email field until somebody asks for it, which is what keeps
   *  the closed sheet down to two choices. */
  more: string;
  or: string;
  app: string;
  /** What we store, plus the Terms and Privacy links. Both anchors required. */
  fine: string;
  sentTitle: string;
  /** Wraps the address: sentBody1 + <strong>address</strong> + sentBody2, so a
   *  language that puts the address before the verb splits it that way. */
  sentBody1: string;
  sentBody2: string;
  /** The field for the code in the mail (SignInCode.astro, 2026-12-15): its
   *  label, its button, and what it says to a short or a wrong code. The apps'
   *  words (Localizable.xcstrings); codeShort's %s is the number of digits. */
  /** Above the code field: the link in the mail leads, the code is the spare (Hidde, 2026-12-30). */
  orCode: string;
  codeLabel: string;
  codeGo: string;
  codeShort: string;
  codeWrong: string;
  /** Under the sent line: where a link that is not in the inbox usually is
   *  (Hidde, 2026-11-20, after Guardian-day sign-ups never got in; the
   *  Slack, Notion and Medium step says the same). */
  spam: string;
  /** Under the email field when the part after the @ is one or two letters
   *  off a known provider (2026-11-16). %s is the corrected address, which
   *  is the button that puts it in. */
  suggest: string;
  /** When the server refused the address because its domain cannot receive
   *  mail (2026-11-18, the send-email hook); the "Did you mean" line stays
   *  under it when there is a corrected address. */
  noMail: string;
  /** The unticked box under the send button (Hidde, 2026-12-08, "Ja, bouw
   *  het"; AllTrails' place for it, drafts/design-2026-12-08-mail-consent/).
   *  Ticked, it turns on both the weekly tree mail and product updates; these
   *  exact words are stored with the yes (supabase/mail-consent.sql). */
  mailBox: string;
  /** On the check-your-inbox step: back to the field to fix the address. */
  change: string;
  /** Labels a screen reader gets, which were English on every page until
   *  2026-09-02. */
  close: string;
  emailLabel: string;
}

export const SIGNIN: Record<Lang, SignInStrings> = {
  en: {
    title: "Keep your trees on every device",
    sub: "An account keeps what you collect and save.",
    subNamed: "Sign in to save %s. An account keeps what you collect, on every device you use.",
    titleFeedback: "Sign in to have your say",
    titleExpired: "That link has expired",
    subExpired: "A sign-in link works once and only for a short while. You can ask for a new one below.",
    subFeedback: "We check every vote, correction and tip, and your account lets us tell you what came of it.",
    titleContribute: "You need an account to add a tree",
    subContribute: "Your account keeps the trees you send, so you can see what happened to each one.",
    titleAmbassador: "Sign in to apply",
    subAmbassador: "We use your account to write to you about the list.",
    titleFollow: "Sign in to follow %s",
    subFollow: "An account keeps who you follow, on every device.",
    placeholder: "you@example.com",
    send: "Email me a magic link",
    google: "Continue with Google",
    apple: "Continue with Apple",
    appTitle: "Ancient Trees works better in the app",
    openApp: "Continue in the app",
    emailBtn: "Continue with email",
    more: "More options",
    or: "or",
    app: "Get the app",
    // An absolute about what we hold stood here until 2026-08-28, and it had
    // been false since saves, profiles and follows arrived. The app's sign-in
    // sheet said the same thing and was corrected the same hour; both surfaces
    // say what we hold and let the list be the limit.
    fine: 'By continuing you agree to the <a href="/terms">Terms</a> and the <a href="/privacy">Privacy</a> notice.',
    sentTitle: "Check your inbox",
    sentBody1: "Tap the magic link in the email we sent to ",
    sentBody2: ".",
    spam: "Not there? Look in your spam folder.",
    suggest: "Did you mean %s?",
    noMail: "That address can't receive mail.",
    mailBox: "Get our weekly tree mail and product updates",
    change: "Use a different address",
    close: "Close",
    emailLabel: "Email address",
    orCode: "Or type the code from the email",
    codeLabel: "Sign-in code",
    codeGo: "Sign in",
    codeShort: "That code is %s digits.",
    codeWrong: "That code did not work. Check it, or ask for a new one.",
  },
  es: {
    title: "Tus árboles en todos tus dispositivos",
    sub: "Con una cuenta conservas lo que coleccionas y guardas.",
    subNamed: "Inicia sesión para guardar %s. Con una cuenta conservas lo que coleccionas, en todos los dispositivos que uses.",
    titleFeedback: "Inicia sesión para opinar",
    titleExpired: "Ese enlace ha caducado",
    subExpired: "Un enlace de acceso funciona una vez y solo durante un rato. Puedes pedir uno nuevo aquí abajo.",
    subFeedback: "Revisamos cada voto, corrección y sugerencia, y con tu cuenta podemos contarte qué pasó con ellos.",
    titleContribute: "Necesitas una cuenta para añadir un árbol",
    subContribute: "Tu cuenta guarda los árboles que envías, así que puedes ver qué pasó con cada uno.",
    titleAmbassador: "Inicia sesión para solicitarlo",
    subAmbassador: "Usamos tu cuenta para escribirte sobre la lista.",
    titleFollow: "Inicia sesión para seguir a %s",
    subFollow: "Tu cuenta guarda a quién sigues, en todos tus dispositivos.",
    placeholder: "tu@ejemplo.com",
    send: "Envíame un enlace mágico",
    google: "Continuar con Google",
    apple: "Continuar con Apple",
    appTitle: "Ancient Trees funciona mejor en la app",
    openApp: "Continuar en la app",
    emailBtn: "Continuar con email",
    more: "Más opciones",
    or: "o",
    // Read "Consigue acceso anticipado" until 2026-09-02, which is "Get early
    // access". Hidde changed the English back to "Get the app" on 2026-08-24
    // ("why would you do that, change it back") and the Spanish was missed.
    app: "Descarga la app",
    fine: 'Al continuar aceptas las <a href="/terms">Condiciones</a> y la <a href="/privacy">Política de privacidad</a>.',
    sentTitle: "Mira tu bandeja de entrada",
    sentBody1: "Toca el enlace mágico del correo que hemos enviado a ",
    sentBody2: ".",
    spam: "¿No lo ves? Mira en la carpeta de spam.",
    suggest: "¿Querías decir %s?",
    noMail: "Esa dirección no puede recibir correo.",
    mailBox: "Recibir nuestro correo semanal de árboles y las novedades del producto",
    change: "Usar otra dirección",
    close: "Cerrar",
    emailLabel: "Dirección de email",
    orCode: "O escribe el código del correo",
    codeLabel: "Código de acceso",
    codeGo: "Iniciar sesión",
    codeShort: "Ese código tiene %s dígitos.",
    codeWrong: "Ese código no ha funcionado. Revísalo o pide uno nuevo.",
  },
  it: {
    title: "I tuoi alberi su ogni dispositivo",
    sub: "Con un account conservi gli alberi che collezioni e salvi.",
    subNamed: "Accedi per salvare %s. Con un account conservi gli alberi che collezioni, su ogni dispositivo che usi.",
    titleFeedback: "Accedi per dire la tua",
    titleExpired: "Quel link è scaduto",
    subExpired: "Un link di accesso funziona una volta e solo per poco tempo. Puoi chiederne uno nuovo qui sotto.",
    subFeedback: "Controlliamo ogni voto, correzione e segnalazione, e con il tuo account possiamo dirti com'è andata.",
    titleContribute: "Serve un account per aggiungere un albero",
    subContribute: "Il tuo account conserva gli alberi che invii, così puoi vedere com'è andata con ciascuno.",
    titleAmbassador: "Accedi per candidarti",
    subAmbassador: "Usiamo il tuo account per scriverti sulla lista.",
    titleFollow: "Accedi per seguire %s",
    subFollow: "Il tuo account ricorda chi segui, su ogni dispositivo.",
    placeholder: "tu@esempio.com",
    send: "Inviami un magic link",
    google: "Continua con Google",
    apple: "Continua con Apple",
    appTitle: "Ancient Trees funziona meglio nell'app",
    openApp: "Continua nell'app",
    emailBtn: "Continua con l'email",
    more: "Altre opzioni",
    or: "o",
    app: "Scarica l'app",
    fine: 'Continuando accetti i <a href="/terms">Termini</a> e l\'informativa sulla <a href="/privacy">Privacy</a>.',
    sentTitle: "Controlla la posta",
    sentBody1: "Tocca il magic link nell'email che abbiamo inviato a ",
    sentBody2: ".",
    spam: "Non lo trovi? Guarda nella cartella spam.",
    suggest: "Intendevi %s?",
    noMail: "Questo indirizzo non può ricevere posta.",
    mailBox: "Ricevi la nostra mail settimanale sugli alberi e le novità del prodotto",
    change: "Usa un altro indirizzo",
    close: "Chiudi",
    emailLabel: "Indirizzo email",
    orCode: "Oppure inserisci il codice dell'email",
    codeLabel: "Codice di accesso",
    codeGo: "Accedi",
    codeShort: "Il codice ha %s cifre.",
    codeWrong: "Quel codice non ha funzionato. Controllalo, o chiedine uno nuovo.",
  },
  nl: {
    title: "Je bomen op elk apparaat",
    sub: "Met een account houd je wat je verzamelt en opslaat.",
    subNamed: "Log in om %s op te slaan. Met een account houd je wat je verzamelt, op elk apparaat dat je gebruikt.",
    titleFeedback: "Log in om je mening te geven",
    titleExpired: "Die link is verlopen",
    subExpired: "Een inloglink werkt één keer en maar kort. Je kunt hieronder een nieuwe aanvragen.",
    subFeedback: "We bekijken elke stem, correctie en tip, en via je account kunnen we je laten weten wat ermee is gebeurd.",
    titleContribute: "Je hebt een account nodig om een boom toe te voegen",
    subContribute: "Je account bewaart de bomen die je stuurt, zodat je kunt zien wat er met elke boom is gebeurd.",
    titleAmbassador: "Log in om je aan te melden",
    subAmbassador: "Via je account nemen we contact met je op over de lijst.",
    titleFollow: "Log in om %s te volgen",
    subFollow: "Je account onthoudt wie je volgt, op elk apparaat.",
    placeholder: "jij@voorbeeld.nl",
    send: "Mail me een magic link",
    google: "Doorgaan met Google",
    apple: "Doorgaan met Apple",
    appTitle: "Ancient Trees werkt beter in de app",
    openApp: "Ga verder in de app",
    emailBtn: "Verdergaan met e-mail",
    more: "Meer opties",
    or: "of",
    app: "Download de app",
    fine: 'Als je doorgaat ga je akkoord met de <a href="/terms">Voorwaarden</a> en de <a href="/privacy">Privacyverklaring</a>.',
    sentTitle: "Kijk in je inbox",
    sentBody1: "Tik op de magic link in de mail die we naar ",
    sentBody2: " hebben gestuurd.",
    spam: "Niet gevonden? Kijk in je spammap.",
    suggest: "Bedoel je %s?",
    noMail: "Dit adres kan geen mail ontvangen.",
    mailBox: "Ontvang onze wekelijkse boommail en productupdates",
    change: "Ander adres gebruiken",
    close: "Sluiten",
    emailLabel: "E-mailadres",
    orCode: "Of typ de code uit de mail",
    codeLabel: "Inlogcode",
    codeGo: "Inloggen",
    codeShort: "Die code heeft %s cijfers.",
    codeWrong: "Die code werkte niet. Controleer hem, of vraag een nieuwe aan.",
  },
  de: {
    title: "Deine Bäume auf jedem Gerät",
    sub: "Mit einem Konto bleibt alles erhalten, was du sammelst und speicherst.",
    subNamed: "Melde dich an, um %s zu speichern. Mit einem Konto bleibt auf jedem deiner Geräte erhalten, was du sammelst.",
    titleFeedback: "Melde dich an, um mitzureden",
    titleExpired: "Dieser Link ist abgelaufen",
    subExpired: "Ein Anmeldelink funktioniert einmal und nur kurze Zeit. Unten kannst du einen neuen anfordern.",
    subFeedback: "Wir prüfen jede Stimme, jede Korrektur und jeden Hinweis, und über dein Konto können wir dir sagen, was daraus geworden ist.",
    titleContribute: "Für einen neuen Baum brauchst du ein Konto",
    subContribute: "In deinem Konto findest du die Bäume, die du geschickt hast, und siehst, was aus jedem geworden ist.",
    titleAmbassador: "Melde dich an, um dich zu bewerben",
    subAmbassador: "Wir nutzen dein Konto, um dir wegen der Liste zu schreiben.",
    titleFollow: "Melde dich an, um %s zu folgen",
    subFollow: "Dein Konto merkt sich, wem du folgst, auf jedem Gerät.",
    placeholder: "du@beispiel.de",
    send: "Schick mir einen Magic Link",
    google: "Weiter mit Google",
    apple: "Weiter mit Apple",
    appTitle: "Ancient Trees funktioniert besser in der App",
    openApp: "Weiter in der App",
    emailBtn: "Weiter mit E-Mail",
    more: "Weitere Optionen",
    or: "oder",
    app: "App laden",
    fine: 'Wenn du fortfährst, stimmst du den <a href="/terms">AGB</a> und der <a href="/privacy">Datenschutzerklärung</a> zu.',
    sentTitle: "Schau in dein Postfach",
    sentBody1: "Tippe auf den Magic Link in der E-Mail, die wir an ",
    sentBody2: " geschickt haben.",
    spam: "Nicht da? Schau in deinen Spam-Ordner.",
    suggest: "Meintest du %s?",
    noMail: "Diese Adresse kann keine Mails empfangen.",
    mailBox: "Unsere wöchentliche Baum-Mail und Produktneuigkeiten erhalten",
    change: "Andere Adresse verwenden",
    close: "Schließen",
    emailLabel: "E-Mail-Adresse",
    orCode: "Oder gib den Code aus der E-Mail ein",
    codeLabel: "Anmeldecode",
    codeGo: "Anmelden",
    codeShort: "Der Code hat %s Ziffern.",
    codeWrong: "Der Code hat nicht funktioniert. Prüf ihn oder fordere einen neuen an.",
  },
  pt: {
    title: "As tuas árvores em todos os dispositivos",
    sub: "Uma conta guarda o que colecionas e o que guardas.",
    subNamed: "Inicia sessão para guardar %s. Com uma conta, o que colecionas fica em todos os dispositivos que usas.",
    titleFeedback: "Inicia sessão para dar a tua opinião",
    titleExpired: "Esse link expirou",
    subExpired: "Um link de acesso funciona uma vez e só durante pouco tempo. Podes pedir um novo aqui em baixo.",
    subFeedback: "Verificamos cada voto, correção e sugestão, e com a tua conta podemos dizer-te o que aconteceu a cada um.",
    titleContribute: "Precisas de uma conta para adicionar uma árvore",
    subContribute: "A tua conta guarda as árvores que envias, para poderes ver o que aconteceu a cada uma.",
    titleAmbassador: "Inicia sessão para te candidatares",
    subAmbassador: "Usamos a tua conta para te escrever sobre a lista.",
    titleFollow: "Inicia sessão para seguir %s",
    subFollow: "A tua conta guarda quem segues, em todos os teus dispositivos.",
    placeholder: "tu@exemplo.com",
    send: "Envia-me um link mágico",
    google: "Continuar com Google",
    apple: "Continuar com Apple",
    appTitle: "A Ancient Trees funciona melhor na app",
    openApp: "Continuar na app",
    emailBtn: "Continuar com email",
    more: "Mais opções",
    or: "ou",
    app: "Obter a app",
    fine: 'Ao continuares, aceitas os <a href="/terms">Termos</a> e a <a href="/privacy">Política de Privacidade</a>.',
    sentTitle: "Vê a tua caixa de entrada",
    sentBody1: "Toca no link mágico do email que enviámos para ",
    sentBody2: ".",
    spam: "Não o encontras? Vê na pasta de spam.",
    suggest: "Querias dizer %s?",
    noMail: "Este endereço não pode receber emails.",
    mailBox: "Receber o nosso email semanal de árvores e as novidades do produto",
    change: "Usar outro endereço",
    close: "Fechar",
    emailLabel: "Endereço de email",
    orCode: "Ou escreve o código do email",
    codeLabel: "Código de acesso",
    codeGo: "Iniciar sessão",
    codeShort: "O código tem %s dígitos.",
    codeWrong: "Esse código não funcionou. Verifica-o ou pede um novo.",
  },
  fr: {
    title: "Vos arbres sur tous vos appareils",
    sub: "Un compte conserve ce que vous collectionnez et enregistrez.",
    subNamed: "Connectez-vous pour enregistrer %s. Un compte conserve ce que vous collectionnez, sur tous les appareils que vous utilisez.",
    titleFeedback: "Connectez-vous pour donner votre avis",
    titleExpired: "Ce lien a expiré",
    subExpired: "Un lien de connexion ne fonctionne qu'une fois et pendant peu de temps. Vous pouvez en demander un nouveau ci-dessous.",
    subFeedback: "Nous vérifions chaque vote, correction et suggestion, et votre compte nous permet de vous dire ce qu'il en est advenu.",
    titleContribute: "Il vous faut un compte pour ajouter un arbre",
    subContribute: "Votre compte conserve les arbres que vous envoyez, pour que vous puissiez voir ce qu'il est advenu de chacun.",
    titleAmbassador: "Connectez-vous pour postuler",
    subAmbassador: "Votre compte nous permet de vous écrire au sujet de la liste.",
    titleFollow: "Connectez-vous pour suivre %s",
    subFollow: "Votre compte garde les personnes que vous suivez, sur tous vos appareils.",
    placeholder: "vous@exemple.com",
    send: "Envoyez-moi un lien magique",
    google: "Continuer avec Google",
    apple: "Continuer avec Apple",
    appTitle: "Ancient Trees fonctionne mieux dans l'app",
    openApp: "Continuer dans l'app",
    emailBtn: "Continuer avec l'e-mail",
    more: "Plus d'options",
    or: "ou",
    app: "Télécharger l'app",
    fine: 'En continuant, vous acceptez les <a href="/terms">Conditions</a> et la <a href="/privacy">Politique de confidentialité</a>.',
    sentTitle: "Regardez votre boîte mail",
    sentBody1: "Touchez le lien magique dans l'e-mail envoyé à ",
    sentBody2: ".",
    spam: "Introuvable ? Regardez dans vos spams.",
    suggest: "Vouliez-vous dire %s ?",
    noMail: "Cette adresse ne peut pas recevoir d'e-mails.",
    mailBox: "Recevoir notre e-mail hebdomadaire sur les arbres et les nouveautés",
    change: "Utiliser une autre adresse",
    close: "Fermer",
    emailLabel: "Adresse e-mail",
    orCode: "Ou saisissez le code reçu par e-mail",
    codeLabel: "Code de connexion",
    codeGo: "Se connecter",
    codeShort: "Ce code compte %s chiffres.",
    codeWrong: "Ce code n'a pas fonctionné. Vérifiez-le ou demandez-en un nouveau.",
  },
  ja: {
    title: "どの端末でも見られる自分の木",
    sub: "アカウントがあれば、集めた木や保存した木が残ります。",
    subNamed: "ログインすると%sを保存できます。アカウントがあれば、集めた木は使うどの端末にも残ります。",
    titleFeedback: "ログインして意見を伝える",
    titleExpired: "このリンクは期限切れです",
    subExpired: "ログインリンクは短い時間に1回だけ使えます。下から新しいリンクをリクエストできます。",
    subFeedback: "投票も訂正も情報も、すべて確認します。結果はアカウントにお知らせします。",
    titleContribute: "木を追加するにはアカウントが必要です",
    subContribute: "アカウントが送った木を保存するので、それぞれがどうなったかを確認できます。",
    titleAmbassador: "ログインして応募する",
    subAmbassador: "リストについての連絡はアカウント宛てに届きます。",
    titleFollow: "ログインして%sをフォローする",
    subFollow: "フォローした人はアカウントに残り、どの端末でも見られます。",
    placeholder: "sample@example.com",
    send: "マジックリンクをメールで送る",
    google: "Googleで続ける",
    apple: "Appleで続ける",
    appTitle: "Ancient Trees はアプリのほうが快適",
    openApp: "アプリで続ける",
    emailBtn: "メールで続ける",
    more: "その他の方法",
    or: "または",
    app: "アプリを入手",
    fine: '続けると、<a href="/terms">利用規約</a>と<a href="/privacy">プライバシーポリシー</a>に同意したことになります。',
    sentTitle: "受信トレイをご確認ください",
    sentBody1: "",
    sentBody2: "に送ったメールのマジックリンクをタップしてください。",
    spam: "届いていない場合は、迷惑メールフォルダをご確認ください。",
    suggest: "もしかして %s?",
    noMail: "このアドレスはメールを受け取れません。",
    mailBox: "毎週の木のメールと製品のお知らせを受け取る",
    change: "別のアドレスを使う",
    close: "閉じる",
    emailLabel: "メールアドレス",
    orCode: "またはメールのコードを入力",
    codeLabel: "ログインコード",
    codeGo: "ログイン",
    codeShort: "コードは%s桁です。",
    codeWrong: "そのコードは使えませんでした。確認するか、新しいコードをリクエストしてください。",
  },
};

/** The dialog's copy for a page's language. An unlisted language gets the
 *  WHOLE English object rather than English filled in key by key: a dialog in
 *  two languages reads as a fault, where an English one reads as a choice. */
export function signInCopy(lang: string | undefined): SignInStrings {
  return SIGNIN[(lang ?? "en") as Lang] ?? SIGNIN.en;
}
