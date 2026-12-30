// The opening screen's photographs: there, the screen's own size, and the one
// whose licence asks for a name has it (Kit/Heroes.swift).
import Testing
import UIKit
@testable import AncientTrees

@MainActor
struct HeroesTests {
    @Test func everyPhotographIsThereAtFullSize() throws {
        for name in Heroes.names {
            let url = try #require(Bundle.main.url(forResource: name, withExtension: "jpg"), "\(name) is not in the app")
            let cg = try #require(UIImage(contentsOfFile: url.path)?.cgImage)
            #expect(cg.width == 1320 && cg.height == 2868, "\(name) is \(cg.width) x \(cg.height)")
        }
    }
    @Test func theCreativeCommonsOneIsCredited() {
        #expect(Heroes.credits["hero-1"]?.contains("CC BY-SA 4.0") == true)
        #expect(Set(Heroes.credits.keys).isSubset(of: Heroes.names))
    }
}
