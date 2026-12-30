// The photograph at the top of Discover, and a different one every time the
// app is opened.
//
// Hidde, 2026-08-29, having picked four out of six candidates: "B D E en F zijn
// heel vet kunnen we die afwisselend tonen als je de app opent", and then, to
// be exact about it: "als in elke keer als je de app opent toon je een andere".
// Down to three on 2026-09-04: the conifer (hero-4, Paul Yong) read as a
// tangle rather than a tree at this size ("deze cover foto van deze den vind
// ik te rommelig"), so it left both Discover and the opening cover, which
// share this list. The file is gone from Heroes/ as well; nothing else
// referenced it.
//
// NOT ON THE LAUNCH SCREEN, which is where the words "as you open the app"
// point first. iOS launch screens are static by design and Apple's own
// guidance is that they are not a place for branding or a photograph, because
// they must look like the first frame of the app rather than a poster in front
// of it. Every reference here opens straight into its content: AllTrails,
// komoot and Google Maps all land on the map. So the picture goes where a
// picture belongs, at the top of the browse tab, which is also exactly what
// ancienttrees.app does with its own hero.
//
// IN ORDER RATHER THAN AT RANDOM. Random repeats: on three images a shuffle
// shows you the same one twice in a row a third of the time, which is the
// one thing a rotation is supposed to avoid. A counter in UserDefaults steps
// through them, so opening the app three times shows all three.
//
// The photographs are the free Unsplash License, which asks for no visible
// credit. The names are recorded here because hard rule 4 says an attribution
// is kept wherever the licence does not force it onto the page, and because
// the website's own hero lost its photographer for three weeks when the file
// holding that line was deleted.
//
//   hero-1  Colin Lloyd       unsplash.com/photos/U5pP4ugOhFo
//   hero-2  Cheng Shi Song    unsplash.com/photos/Uewfi5cV_-w
//   hero-3  Kaijun Zhu        unsplash.com/photos/GBbLT1HU_IA
//
// They are DECORATION and they are never labelled as a tree we map, which is
// the line hard rule 2 draws: a photograph beside a tree's name is evidence,
// and one of these beside a name would be an invention. There is no name on
// this band for that reason.

import Foundation
import UIKit

// NEW SET, 2026-10-14 (Hidde picked them from the real cover, side by side:
// a whole tree, daylight, something for scale, over crown close-ups):
//   hero-1  Tsukazaki no Kusu (kmt_001 on our map), Higa4 on
//           Wikimedia Commons, CC0, so no credit. Replaced Hidde's Kofuji
//           Tenmangu photograph on 2026-11-04 (his pick, option A): that file
//           was 1200 x 1600 stretched to a 2868 screen and read blurry. This
//           one is cut from a 3990 x 6010 original at the screen's own
//           1320 x 2868, not lifted (it measured 132 of 255).
//   hero-2  Kaijun Zhu, Unsplash (the camphor with the roots, was hero-3;
//           the one Hidde kept from the first set)
//   hero-3  General Sherman, Eric Kilby, CC BY-SA 2.0: TAKEN OUT 2026-12-08.
//           CC 1.0 to 3.0 are off since 2026-12-06 (no cure period), and the
//           cover became the sign-in wall the same day, where a credit line
//           would sit among the buttons. `credits` stays for a later photo.
// All three lifted in the midtones (gamma 0.78, out/tmp/hero_lift.py) on the
// same day: they measured 87 to 95 of 255 and read dark (Hidde). An
// adaptation, which CC BY-SA allows under the same licence.
//
// THREE AGAIN, 2026-12-28 (Hidde: "Ja, zet ze erin"; the yew is his pick):
//   hero-2  the Stanmer Churchyard Yew (bhm_003), sent by a reader through the
//           app; the terms let us edit it and use it to tell people about us.
//           1200 x 1600, so lifted a little soft, as sharp as the Unsplash
//           camphor (1200 x 1500) it replaced. Gamma 0.66: it measured 62.
//   hero-3  the Lietzensee Plane, Berlin (ber_016), Leonhard Lenz on Wikimedia
//           Commons, CC0, cut from a 5584 x 8368 original. Gamma 0.85.
//
// HIDDE'S OWN THREE, 2026-12-30 ("beter deze splashscreens"), all cut from files of
// 1,500 or 1,600 pixels high, so a little soft on the biggest phones:
//   hero-1  the Camphor of Atsuta Shrine, Nagoya (ngy_002), Tomio344456 on Wikimedia
//           Commons, CC BY-SA 4.0: credited on the cover. Cropped, gamma 0.8.
//   hero-2  the Great Baobab of Mirbat, Oman (mrb_001), sent by a reader; a new
//           person sees this one first. Gamma 0.8.
//   hero-3  the clipped yews of Painswick (pns_001), sent by a reader.
public enum Heroes {
    public static let names = ["hero-1", "hero-2", "hero-3"]

    /// The credit a licence obliges us to show, per photograph; nil where the
    /// licence asks for none (our own, Unsplash).
    public static let credits: [String: String] = ["hero-1": "Tomio344456, CC BY-SA 4.0"]
    public static var credit: String? { credits[current] }

    private static let key = "hero.index.v1"

    /// The one for this launch, resolved once so a redraw cannot swap the
    /// picture out from under somebody mid-scroll.
    public static let current: String = {
        let defaults = UserDefaults.standard
        let next = (defaults.integer(forKey: key) + 1) % names.count
        defaults.set(next, forKey: key)
        return names[next]
    }()

    /// LOADED FROM THE BUNDLE, not from the asset catalogue, because that is
    /// where these files actually are: they sit in Heroes/ as ordinary jpgs
    /// and the synchronized group copies them into the bundle root. The first
    /// version of this used `Image("hero-1")`, which asks the asset catalogue,
    /// finds nothing and draws NOTHING AT ALL: the band rendered as a grey
    /// gradient with the words on it and no photograph, and it took a
    /// screenshot to see it because a missing image is not a build error.
    public static var image: UIImage? {
        guard let url = Bundle.main.url(forResource: current, withExtension: "jpg"),
              let data = try? Data(contentsOf: url) else { return nil }
        return UIImage(data: data)
    }
}
