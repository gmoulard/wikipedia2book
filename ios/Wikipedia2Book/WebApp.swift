// This file is part of Wikipedia2Book
// <https://github.com/gmoulard/wikipedia2book>.
// Copyright (c) 2026 Guillaume Moulard.
//
// This program is free software: you can redistribute it and/or modify
// it under the terms of the GNU Affero General Public License as published
// by the Free Software Foundation, version 3.
//
// This program is distributed in the hope that it will be useful,
// but WITHOUT ANY WARRANTY; without even the implied warranty of
// MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE.  See the
// GNU Affero General Public License for more details.
//
// You should have received a copy of the GNU Affero General Public License
// along with this program.  If not, see <https://www.gnu.org/licenses/>.

import UIKit
import WebKit

let appHost = "wikipedia2book.toolforge.org"
let startURL = URL(string: "https://\(appHost)/")!
let userAgentMarker = "Wikipedia2BookiOS"

@main
final class AppDelegate: UIResponder, UIApplicationDelegate {
    func application(_ application: UIApplication, configurationForConnecting connectingSceneSession: UISceneSession, options: UIScene.ConnectionOptions) -> UISceneConfiguration {
        UISceneConfiguration(name: "Default", sessionRole: connectingSceneSession.role)
    }
}

final class SceneDelegate: UIResponder, UIWindowSceneDelegate {
    var window: UIWindow?

    func scene(_ scene: UIScene, willConnectTo session: UISceneSession, options connectionOptions: UIScene.ConnectionOptions) {
        guard let windowScene = scene as? UIWindowScene else { return }
        let window = UIWindow(windowScene: windowScene)
        window.rootViewController = WebViewController()
        window.makeKeyAndVisible()
        self.window = window
    }
}

func localized(_ key: String) -> String {
    NSLocalizedString(key, comment: "")
}

final class WebViewController: UIViewController, WKNavigationDelegate, WKUIDelegate, WKDownloadDelegate {
    private var webView: WKWebView!
    private var downloads: [ObjectIdentifier: URL] = [:]

    override func loadView() {
        let configuration = WKWebViewConfiguration()
        configuration.applicationNameForUserAgent = [configuration.applicationNameForUserAgent, userAgentMarker].compactMap { $0 }.joined(separator: " ")
        webView = makeWebView(configuration)
        view = webView
    }

    override func viewDidLoad() {
        super.viewDidLoad()
        webView.load(URLRequest(url: startURL))
    }

    private func makeWebView(_ configuration: WKWebViewConfiguration) -> WKWebView {
        let created = WKWebView(frame: .zero, configuration: configuration)
        created.navigationDelegate = self
        created.uiDelegate = self
        created.isOpaque = false
        created.backgroundColor = .systemBackground
        return created
    }

    static func isExternal(_ url: URL) -> Bool {
        guard let scheme = url.scheme?.lowercased() else { return false }
        if scheme == "http" || scheme == "https" { return url.host?.lowercased() != appHost }
        return !["about", "blob", "data"].contains(scheme)
    }

    private func presenter() -> UIViewController {
        var top: UIViewController = self
        while let next = top.presentedViewController, !next.isBeingDismissed { top = next }
        return top
    }

    func webView(_ webView: WKWebView, decidePolicyFor navigationAction: WKNavigationAction, decisionHandler: @escaping (WKNavigationActionPolicy) -> Void) {
        if navigationAction.shouldPerformDownload {
            decisionHandler(.download)
            return
        }
        guard let url = navigationAction.request.url else {
            decisionHandler(.cancel)
            return
        }
        if navigationAction.targetFrame?.isMainFrame != false, Self.isExternal(url) {
            UIApplication.shared.open(url)
            decisionHandler(.cancel)
            return
        }
        decisionHandler(.allow)
    }

    func webView(_ webView: WKWebView, decidePolicyFor navigationResponse: WKNavigationResponse, decisionHandler: @escaping (WKNavigationResponsePolicy) -> Void) {
        decisionHandler(navigationResponse.canShowMIMEType ? .allow : .download)
    }

    func webView(_ webView: WKWebView, navigationAction: WKNavigationAction, didBecome download: WKDownload) {
        download.delegate = self
    }

    func webView(_ webView: WKWebView, navigationResponse: WKNavigationResponse, didBecome download: WKDownload) {
        download.delegate = self
    }

    func webView(_ webView: WKWebView, didFailProvisionalNavigation navigation: WKNavigation!, withError error: Error) {
        loadFailed(webView, error)
    }

    func webView(_ webView: WKWebView, didFail navigation: WKNavigation!, withError error: Error) {
        loadFailed(webView, error)
    }

    // NE PAS laisser une page blanche après un plantage du processus web (mémoire) : on recharge, comme Safari.
    func webViewWebContentProcessDidTerminate(_ webView: WKWebView) {
        webView.reload()
    }

    // NE PAS traiter comme une erreur l'annulation ni l'arrêt d'une navigation changée en téléchargement (WebKitErrorDomain 102).
    private func loadFailed(_ target: WKWebView, _ error: Error) {
        let failure = error as NSError
        if failure.domain == NSURLErrorDomain && failure.code == NSURLErrorCancelled { return }
        if failure.domain == "WebKitErrorDomain" && failure.code == 102 { return }
        let alert = UIAlertController(title: localized("error.title"), message: failure.localizedDescription, preferredStyle: .alert)
        alert.addAction(UIAlertAction(title: localized("button.cancel"), style: .cancel))
        alert.addAction(UIAlertAction(title: localized("button.retry"), style: .default) { _ in
            let failed = failure.userInfo[NSURLErrorFailingURLErrorKey] as? URL
            target.load(URLRequest(url: failed ?? target.url ?? startURL))
        })
        presenter().present(alert, animated: true)
    }

    func webView(_ webView: WKWebView, createWebViewWith configuration: WKWebViewConfiguration, for navigationAction: WKNavigationAction, windowFeatures: WKWindowFeatures) -> WKWebView? {
        if let url = navigationAction.request.url, Self.isExternal(url) {
            UIApplication.shared.open(url)
            return nil
        }
        let popup = makeWebView(configuration)
        let controller = UIViewController()
        controller.view = popup
        controller.navigationItem.rightBarButtonItem = UIBarButtonItem(systemItem: .close, primaryAction: UIAction { [weak controller] _ in
            controller?.dismiss(animated: true)
        })
        presenter().present(UINavigationController(rootViewController: controller), animated: true)
        return popup
    }

    func webViewDidClose(_ webView: WKWebView) {
        guard webView !== self.webView else { return }
        var owner: UIResponder? = webView
        while let next = owner?.next {
            if let controller = next as? UIViewController {
                controller.dismiss(animated: true)
                return
            }
            owner = next
        }
    }

    // NE PAS retirer ces trois panneaux : sans eux, WKWebView ignore alert() et confirm() renvoie toujours false (relance de génération après un plantage).
    func webView(_ webView: WKWebView, runJavaScriptAlertPanelWithMessage message: String, initiatedByFrame frame: WKFrameInfo, completionHandler: @escaping () -> Void) {
        let alert = UIAlertController(title: nil, message: message, preferredStyle: .alert)
        alert.addAction(UIAlertAction(title: localized("button.ok"), style: .default) { _ in completionHandler() })
        presenter().present(alert, animated: true)
    }

    func webView(_ webView: WKWebView, runJavaScriptConfirmPanelWithMessage message: String, initiatedByFrame frame: WKFrameInfo, completionHandler: @escaping (Bool) -> Void) {
        let alert = UIAlertController(title: nil, message: message, preferredStyle: .alert)
        alert.addAction(UIAlertAction(title: localized("button.cancel"), style: .cancel) { _ in completionHandler(false) })
        alert.addAction(UIAlertAction(title: localized("button.ok"), style: .default) { _ in completionHandler(true) })
        presenter().present(alert, animated: true)
    }

    func webView(_ webView: WKWebView, runJavaScriptTextInputPanelWithPrompt prompt: String, defaultText: String?, initiatedByFrame frame: WKFrameInfo, completionHandler: @escaping (String?) -> Void) {
        let alert = UIAlertController(title: nil, message: prompt, preferredStyle: .alert)
        alert.addTextField { $0.text = defaultText }
        alert.addAction(UIAlertAction(title: localized("button.cancel"), style: .cancel) { _ in completionHandler(nil) })
        alert.addAction(UIAlertAction(title: localized("button.ok"), style: .default) { [weak alert] _ in completionHandler(alert?.textFields?.first?.text ?? "") })
        presenter().present(alert, animated: true)
    }

    func download(_ download: WKDownload, decideDestinationUsing response: URLResponse, suggestedFilename: String, completionHandler: @escaping (URL?) -> Void) {
        let folder = FileManager.default.temporaryDirectory.appendingPathComponent(UUID().uuidString, isDirectory: true)
        do {
            try FileManager.default.createDirectory(at: folder, withIntermediateDirectories: true)
        } catch {
            showError(error)
            completionHandler(nil)
            return
        }
        let name = suggestedFilename.isEmpty ? "Wikipedia2Book" : suggestedFilename
        let destination = folder.appendingPathComponent(name)
        downloads[ObjectIdentifier(download)] = destination
        completionHandler(destination)
    }

    func downloadDidFinish(_ download: WKDownload) {
        guard let file = downloads.removeValue(forKey: ObjectIdentifier(download)) else { return }
        share(file)
    }

    func download(_ download: WKDownload, didFailWithError error: Error, resumeData: Data?) {
        if let file = downloads.removeValue(forKey: ObjectIdentifier(download)) {
            try? FileManager.default.removeItem(at: file.deletingLastPathComponent())
        }
        showError(error)
    }

    private func share(_ file: URL) {
        let sheet = UIActivityViewController(activityItems: [file], applicationActivities: nil)
        sheet.completionWithItemsHandler = { _, _, _, _ in
            try? FileManager.default.removeItem(at: file.deletingLastPathComponent())
        }
        if let popover = sheet.popoverPresentationController {
            popover.sourceView = view
            popover.sourceRect = CGRect(x: view.bounds.midX, y: view.bounds.midY, width: 0, height: 0)
            popover.permittedArrowDirections = []
        }
        presenter().present(sheet, animated: true)
    }

    private func showError(_ error: Error) {
        let alert = UIAlertController(title: localized("error.download"), message: error.localizedDescription, preferredStyle: .alert)
        alert.addAction(UIAlertAction(title: localized("button.ok"), style: .default))
        presenter().present(alert, animated: true)
    }
}
