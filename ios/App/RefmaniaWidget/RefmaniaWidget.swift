import WidgetKit
import SwiftUI

// Ana ekran widget'ı: "Günün pozisyonu" numarası; dokununca 3 Saniye açılır.
struct DailyEntry: TimelineEntry { let date: Date; let no: Int }

func refDayNo(_ d: Date) -> Int {
    let c = Calendar.current.dateComponents([.year, .month, .day], from: d)
    var u = Calendar(identifier: .gregorian); u.timeZone = TimeZone(identifier: "UTC")!
    guard let a = u.date(from: c), let e = u.date(from: DateComponents(year: 2026, month: 11, day: 19)) else { return 1 }
    return Int((a.timeIntervalSince(e) / 86400).rounded()) + 1
}

struct DailyProvider: TimelineProvider {
    func placeholder(in context: Context) -> DailyEntry { DailyEntry(date: Date(), no: refDayNo(Date())) }
    func getSnapshot(in context: Context, completion: @escaping (DailyEntry) -> Void) { completion(placeholder(in: context)) }
    func getTimeline(in context: Context, completion: @escaping (Timeline<DailyEntry>) -> Void) {
        let now = Date(); let cal = Calendar.current
        let next = cal.startOfDay(for: cal.date(byAdding: .day, value: 1, to: now) ?? now.addingTimeInterval(86400))
        completion(Timeline(entries: [DailyEntry(date: now, no: refDayNo(now))], policy: .after(next)))
    }
}

struct WText { let title: String; let sub: String; let btn: String }
func wText() -> WText {
    let l = String((Locale.preferredLanguages.first ?? "tr").prefix(2))
    switch l {
    case "tr": return WText(title: "Günün pozisyonu", sub: "3 Saniye: bugünün 3 pozisyonu seni bekliyor", btn: "OYNA")
    case "de": return WText(title: "Szene des Tages", sub: "3 Sekunden: Die 3 Szenen des Tages warten", btn: "SPIELEN")
    case "es": return WText(title: "Jugada del día", sub: "3 Segundos: te esperan las 3 jugadas del día", btn: "JUGAR")
    default: return WText(title: "Call of the day", sub: "3 Seconds: today's 3 incidents are waiting", btn: "PLAY")
    }
}

struct DailyView: View {
    let entry: DailyEntry
    var body: some View {
        let t = wText()
        let gold = Color(red: 0.95, green: 0.76, blue: 0.19)
        VStack(alignment: .leading, spacing: 4) {
            Text("REFMANIA").font(.system(size: 11, weight: .heavy)).foregroundColor(gold).tracking(1.5)
            Text("\(t.title) #\(entry.no)").font(.system(size: 17, weight: .black).italic()).foregroundColor(.white).lineLimit(1).minimumScaleFactor(0.7)
            Text(t.sub).font(.system(size: 13)).foregroundColor(Color(white: 0.72)).lineLimit(3)
            Spacer(minLength: 0)
            Text(t.btn).font(.system(size: 13, weight: .heavy)).foregroundColor(.black)
                .padding(.horizontal, 12).padding(.vertical, 6).background(gold).cornerRadius(8)
        }
        .frame(maxWidth: .infinity, maxHeight: .infinity, alignment: .leading)
        .containerBackground(for: .widget) {
            LinearGradient(colors: [Color(red: 0.10, green: 0.14, blue: 0.25), Color(red: 0.04, green: 0.07, blue: 0.12)], startPoint: .topLeading, endPoint: .bottomTrailing)
        }
        .widgetURL(URL(string: "refmania://3saniye"))
    }
}

struct DailyWidget: Widget {
    var body: some WidgetConfiguration {
        StaticConfiguration(kind: "RefmaniaDaily", provider: DailyProvider()) { DailyView(entry: $0) }
            .configurationDisplayName("Refmania")
            .description("Günün pozisyonu · 3 Saniye")
            .supportedFamilies([.systemSmall, .systemMedium])
    }
}

@main
struct RefmaniaWidgetBundle: WidgetBundle {
    var body: some Widget { DailyWidget() }
}
