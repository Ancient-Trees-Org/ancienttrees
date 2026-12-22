// The tree's photograph in a notification. Apple shows a picture only when an extension
// of the app fetches it: iOS starts this for a message with `mutable-content`
// (scripts/push_send.py apns_body), gives it half a minute, and shows what it hands
// back. No picture, or too slow: the words arrive as they are. Keeps nothing.
import UserNotifications

final class PushPhoto: UNNotificationServiceExtension {
    private var done: ((UNNotificationContent) -> Void)?
    private var content: UNMutableNotificationContent?

    override func didReceive(_ request: UNNotificationRequest,
                             withContentHandler handler: @escaping (UNNotificationContent) -> Void) {
        done = handler
        content = request.content.mutableCopy() as? UNMutableNotificationContent
        guard let text = request.content.userInfo["image"] as? String,
              let url = URL(string: text), url.scheme == "https" else { return finish() }
        URLSession.shared.downloadTask(with: url) { [weak self] file, answer, _ in
            if let file, (answer as? HTTPURLResponse)?.statusCode == 200 {
                // iOS reads the kind of picture from the name, and moves the file away itself.
                let named = FileManager.default.temporaryDirectory.appendingPathComponent(UUID().uuidString + ".jpg")
                if (try? FileManager.default.moveItem(at: file, to: named)) != nil,
                   let photo = try? UNNotificationAttachment(identifier: "tree", url: named) {
                    self?.content?.attachments = [photo]
                }
            }
            self?.finish()
        }.resume()
    }

    override func serviceExtensionTimeWillExpire() { finish() }

    private func finish() {
        guard let done, let content else { return }
        self.done = nil
        done(content)
    }
}
