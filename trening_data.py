# -*- coding: utf-8 -*-
"""
RoadTo — treść stron „Strefy tętna" i „Regeneracja" (kody QR 7 i 10 w książce).

Tekst 1:1 z Framera (src_pages), tylko uporządkowany: przy imporcie pogrubienia
w środku zdań i pola „Tętno / Cel / Czas" rozpadły się na osobne akordeony.
Bloki jak w zdrowie_data.py: ("h", ...), ("p", "**pogrubienie**"), ("ul", [...]),
plus ("tip", "Wskazówka trenera").
Powtórzona przy imporcie „Wskazówka trenera" o śnie została tylko przy „Śnie".
Edytujesz tu, potem `python3 build_site.py`.
"""

STREFY_INTRO = (
    "Podział treningu na strefy tętna pomaga świadomie kontrolować intensywność wysiłku "
    "i lepiej przygotować organizm do górskich wyzwań. Dzięki nim wiesz, kiedy pracujesz "
    "nad wytrzymałością i budowaniem „bazy tlenowej”, a kiedy zwiększasz siłę czy odporność "
    "na większe obciążenia. Warto znać swoje strefy, bo każdy organizm reaguje inaczej – "
    "a trening dopasowany do tętna jest bardziej efektywny i bezpieczny."
)

STREFY = [
    dict(title="Strefa 1 – regeneracyjna (50–60% HRmax)", blocks=[
        ("p", "**Tętno:** 100–120 uderzeń/min (przy HRmax 200)"),
        ("p", "To najspokojniejsza strefa, w której organizm uczy się czerpać energię głównie z tłuszczów. "
              "Treningi w tej intensywności są lekkie i odprężające – tempo spacerowe, w którym możesz "
              "rozmawiać bez zadyszki i cieszyć się widokami. W praktyce to 30–50 minut spokojnego marszu, "
              "lekkiego roweru czy jogi. Idealna opcja po chorobie albo w dni przeznaczone na odpoczynek. "
              "W górach odpowiada dniom aklimatyzacyjnym lub pierwszym etapom trekkingu."),
        ("h", "Podsumowanie"),
        ("ul", [
            "**Główne źródło energii:** wolne kwasy tłuszczowe",
            "**Cel:** organizm uczy się wykorzystywać tłuszcze jako źródło energii.",
            "**Czas trwania treningu:** 30-50 minut",
            "**Idealna do:** regeneracja – to tempo spacerowe, które odpręża. Takie, w którym możesz gadać "
            "bez zadyszki i masz siłę podziwiać widoki. Idealne na pierwszy tydzień po chorobie albo spokojny dzień.",
            "**W górach:** użyteczna w początkowej fazie trekkingu lub w dni aklimatyzacyjne",
        ]),
    ]),
    dict(title="Strefa 2 – baza tlenowa (60–70% HRmax)", blocks=[
        ("p", "**Tętno:** ok. 120–140 uderzeń/min (przy HRmax 200)"),
        ("p", "To fundament przygotowań górskich – serce i płuca stają się bardziej wydolne, a organizm uczy "
              "się wytrzymywać długotrwały wysiłek. Tu również dominuje spalanie tłuszczów, a trening powinien "
              "trwać minimum godzinę – najlepiej 1,5–2h, a u osób wytrenowanych nawet dłużej. Idealna na długie "
              "marsze, rower czy trekking z lekkim plecakiem. W górach to tempo typowych dni marszowych na trasie."),
        ("h", "Podsumowanie"),
        ("ul", [
            "**Główne źródło energii:** wolne kwasy tłuszczowe",
            "**Cel:** poprawa wydolności serca, lepsza praca układu oddechowego, większa odporność na długi wysiłek.",
            "**Czas trwania treningu:** minimum 1h, najlepiej 1,5-2h, a u osób już wytrenowanych nawet do kilku godzin",
            "**Idealna do:** długich marszów, roweru, trekkingów z lekkim plecakiem",
            "**W górach:** Dni marszowe, łagodniejsze etapy wypraw",
        ]),
    ]),
    dict(title="Strefa 3 – wytrzymałość funkcjonalna (70–80% HRmax)", blocks=[
        ("p", "**Tętno:** 140–160 uderzeń/min (przy HRmax 200)"),
        ("p", "Tutaj zaczyna się prawdziwe przygotowanie do gór. Organizm oprócz tłuszczów zaczyna sięgać po "
              "węglowodany, a Ty czujesz, że wysiłek jest już wymagający. To tempo, w którym możesz rozmawiać "
              "tylko krótkimi zdaniami. Trening trwa od 40 minut do 2 godzin – np. intensywne podejścia, "
              "marszobiegi czy trekking z przewyższeniami. Właśnie w tej strefie spędzisz większość czasu "
              "podczas górskich wypraw."),
        ("h", "Podsumowanie"),
        ("ul", [
            "**Główne źródło energii:** wolne kwasy tłuszczowe oraz glikogen",
            "**Cel:** organizm zaczyna korzystać z węglowodanów, wzrasta tolerancja na zmęczenie i obciążenie, "
            "poprawa wytrzymałości oraz wydolności – wysiłek o średniej intensywności, z możliwością rozmowy ale wymagający",
            "**Czas trwania treningu:** 40 minut do 2h",
            "**Idealna do:** intensywnych podejść, marszobiegów, wycieczek z dużym przewyższeniem",
            "**W górach:** wytrzymałość funkcjonalna – tempo górskiego podejścia – tu już czujesz wysiłek. "
            "Możesz mówić, ale krótkimi zdaniami. To właśnie w tej strefie najczęściej znajdziesz się na szlaku",
        ]),
    ]),
    dict(title="Strefa 4 – próg beztlenowy (80–90% HRmax)", blocks=[
        ("p", "**Tętno:** 160–180 uderzeń/min (przy HRmax 200)"),
        ("p", "To strefa dla bardziej zaawansowanych – tutaj budujesz tolerancję na intensywny wysiłek, "
              "rozwijasz zdolności beztlenowe i przygotowujesz organizm na trudne chwile, np. dzień ataku "
              "szczytowego. Trening trwa 30–60 minut i ma formę interwałów, podbiegów czy mocnych podejść "
              "z plecakiem. W górach rzadziej przebywasz w tej strefie, ale warto ją trenować wcześniej, by "
              "być gotowym na najcięższe fragmenty wyprawy."),
        ("h", "Podsumowanie"),
        ("ul", [
            "**Główne źródło energii:** glikogen",
            "**Cel:** zwiększenie tolerancji na intensywny wysiłek, rozwój energii beztlenowej, budowanie wydolności maksymalnej",
            "**Czas trwania treningu:** 30 - 60 minut",
            "**Idealna do:** interwałów, trening przed wyprawą, przygotowania do ataku szczytowego "
            "(polecana osobom już zaawansowanym w trening)",
            "**W górach:** intensywny dzień, podejście z ciężkim plecakiem",
        ]),
    ]),
    dict(title="Strefa 5 – maksymalna (90–100% HRmax)", blocks=[
        ("p", "**Tętno:** 180–200 uderzeń/min (przy HRmax 200)"),
        ("p", "To strefa pełnej mobilizacji – rozwijasz tu VO₂ max, czyli zdolność organizmu do pobierania "
              "i wykorzystywania tlenu. Energia czerpana jest głównie z glikogenu i fosfokreatyny. Treningi są "
              "bardzo krótkie – od kilku sekund do kilkunastu minut intensywnych interwałów. W przygotowaniach "
              "górskich ta strefa ma mniejsze znaczenie praktyczne, ale przydaje się do podniesienia ogólnej "
              "sprawności i „dania organizmowi rezerwy”. W górach rzadko będziesz w niej pracować, chyba że "
              "niesiesz naprawdę ciężki plecak na stromym podejściu."),
        ("h", "Podsumowanie"),
        ("ul", [
            "**Główne źródło energii:** glikogen, fosfokreatyna i pirogronian",
            "**Cel:** poprawa mocy, szybkości, rezerwy energetycznej – kluczowe przy nagłym wysiłku, rozwój VO₂ max "
            "(maksymalnej zdolności do pobierania tlenu), mobilizacja wszystkich systemów energetycznych",
            "**Czas trwania treningu:** 2 do 30 minut (czas sumaryczny samej pracy)",
            "**Idealna do:** bardzo krótkich, intensywnych interwałów i treningów metodą powtórzeniową",
            "**W górach:** Rzadko używana w górach – przydatna w przygotowaniu sportowym.",
        ]),
    ]),
]

STREFY_OUTRO = (
    "Nie stresuj się liczbami – strefy tętna to tylko narzędzie. Najważniejsze, żebyś nauczył się "
    "słuchać swojego ciała i rozpoznawać jego sygnały. Ono zawsze podpowiada, w jakiej jesteś strefie, "
    "nawet jeśli nie patrzysz na zegarek."
)

TIP_SEN = ("Nie licz godzin, licz poranki, po których czujesz się wypoczęta. Jeśli wstajesz zmęczona – "
           "to nie trening trzeba poprawić, tylko sen.")
TIP_GLOWA = ("Regeneracja psychiczna nie polega na „robieniu niczego”, tylko na świadomym byciu obecnym – "
             "w oddechu, w spacerze, w chwili ciszy.")

REGENERACJA_TITLE = "Jak się skutecznie regenerować?"

REGENERACJA = [
    dict(title="Sen", blocks=[
        ("p", "Sen to najprostsza i zarazem najpotężniejsza forma regeneracji, jaką dysponujemy. W czasie snu "
              "organizm przechodzi w tryb odbudowy – mięśnie się naprawiają, układ nerwowy resetuje, a poziom "
              "hormonów (m.in. testosteronu i hormonu wzrostu) wraca do równowagi. Brak snu nie tylko spowalnia "
              "postępy treningowe, ale też zwiększa ryzyko kontuzji i obniża odporność, co w górach może oznaczać "
              "szybkie osłabienie na wysokości."),
        ("h", "Jak spać, żeby naprawdę się regenerować?"),
        ("ul", [
            "**Śpij 7–9 godzin każdej nocy** – to standardowy zakres potrzebny do regeneracji po wysiłku fizycznym.",
            "**Kładź się o stałej porze** – regularność pomaga w stabilizacji rytmu dobowego i poprawia jakość snu.",
            "**Unikaj ekranów** (telefon, komputer, telewizor) na 60 minut przed snem – niebieskie światło hamuje "
            "wydzielanie melatoniny, hormonu snu.",
            "**Zadbaj o środowisko snu:** temperatura w sypialni: 18–20°C, ciemność i cisza (warto używać zatyczek "
            "lub maski na oczy w podróży), przewietrzone pomieszczenie.",
            "**Nie objadaj się tuż przed snem** – ostatni posiłek zjedz 2–3 godziny wcześniej; lekkostrawny, "
            "z przewagą białka i zdrowych tłuszczów.",
            "**Unikaj alkoholu i dużych dawek kofeiny po południu** – obniżają jakość głębokiego snu, nawet jeśli "
            "łatwiej po nich zasnąć.",
        ]),
        ("h", "Sen a góry i przygotowania"),
        ("p", "W górach sen bywa zaburzony przez zmianę wysokości i warunki, dlatego warto wypracować dobry rytm "
              "snu jeszcze w domu. Wysokość sama w sobie obniża jakość snu, dlatego organizm lepiej zniesie "
              "aklimatyzację, jeśli wcześniej nauczysz się odpoczywać głęboko."),
        ("tip", TIP_SEN),
    ]),
    dict(title="Aktywna regeneracja – odpoczynek w ruchu", blocks=[
        ("p", "Regeneracja nie zawsze oznacza bezruch. Właśnie lekki, świadomy ruch pozwala organizmowi szybciej "
              "się zregenerować. Tego typu aktywność pobudza krążenie, dotlenia mięśnie i pomaga usunąć z nich "
              "produkty przemiany materii (np. kwas mlekowy). Dzięki temu ciało odzyskuje elastyczność, a mięśnie "
              "przestają być sztywne i przeciążone."),
        ("p", "Dla osób przygotowujących się do wyprawy w góry to szczególnie ważne – zwiększa zdolność organizmu "
              "do pracy dzień po dniu, dokładnie tak, jak dzieje się podczas trekkingu na dużej wysokości."),
        ("h", "Co robić w dni regeneracyjne"),
        ("p", "Wybieraj aktywności o niskiej intensywności, przy których możesz swobodnie rozmawiać i utrzymać tętno "
              "w strefie tlenowej (ok. 50–60% tętna maksymalnego). Świetne formy to:"),
        ("ul", [
            "spokojny spacer (30–60 minut, najlepiej w terenie, po lesie lub plaży),",
            "joga lub stretching – rozciąga mięśnie, poprawia mobilność, uspokaja układ nerwowy,",
            "jazda na rowerze w lekkim tempie, najlepiej po płaskim terenie,",
            "pływanie – odciąża stawy, jednocześnie poprawia krążenie,",
            "rolowanie mięśni (foam rolling) – delikatny automasaż poprawiający ukrwienie i regenerację tkanek.",
        ]),
        ("h", "Jak często i jak długo"),
        ("ul", [
            "1–2 dni w tygodniu warto poświęcić na aktywną regenerację zamiast pełnego treningu.",
            "30–60 minut spokojnej aktywności w zupełności wystarczy.",
            "Po mocnych treningach nóg lub długich marszach – lekki ruch następnego dnia często przyspiesza "
            "regenerację bardziej niż całkowity odpoczynek.",
        ]),
        ("h", "Najważniejsze zasady"),
        ("ul", [
            "Ruch ma przywracać lekkość, a nie męczyć.",
            "Jeśli po „aktywnej regeneracji” czujesz się wyczerpana – intensywność była zbyt duża.",
            "Unikaj rywalizacji, tempa i presji – to nie jest dzień na wynik, tylko na odzyskanie energii.",
        ]),
    ]),
    dict(title="Odnowa biologiczna – regeneracja dla ciała i mięśni", blocks=[
        ("p", "**Odnowa biologiczna to sposób na** przyspieszenie regeneracji mięśni, poprawę krążenia "
              "i elastyczności tkanek."),
        ("p", "Regularne stosowanie takich metod pozwala skrócić czas potrzebny na powrót do formy po treningach, "
              "zmniejszyć ryzyko przeciążeń i uczucia „sztywnych nóg”, które często pojawia się po długich "
              "podejściach w górach."),
        ("p", "W programie przygotowań do wyprawy warto traktować odnowę biologiczną jako stały element – "
              "**nawet krótka sesja po treningu** lub w dni wolne daje wyraźne efekty."),
        ("h", "Formy odnowy biologicznej"),
        ("ul", [
            "**Rolowanie mięśni (foam rolling)** – samodzielny masaż wałkiem lub piłką.",
            "**Prysznic kontrastowy (zimna/ciepła woda)** – poprawia krążenie i usuwa metabolity.",
            "**Kąpiel w chłodnej wodzie** – łagodzi stany zapalne, redukuje obrzęki.",
            "**Masaż klasyczny lub sportowy** – głęboko rozluźnia napięcia mięśniowe i regeneruje powięź.",
        ]),
        ("h", "Rolowanie mięśni – jak robić to prawidłowo"),
        ("p", "Rolowanie to jedna z najprostszych i najskuteczniejszych form odnowy biologicznej, dostępna dla "
              "każdego. Działa jak delikatny automasaż, który rozluźnia mięśnie, poprawia ich ukrwienie "
              "i elastyczność."),
        ("h", "Zasady ogólne"),
        ("ul", [
            "Roluj się **powoli** – tempo ok. **2–3 cm na sekundę**.",
            "Unikaj kręgosłupa i stawów – roluj tylko mięśnie.",
            "**Nie roluj po kościach** ani bezpośrednio po kontuzji.",
            "W miejscach bardziej napiętych **zatrzymaj się na 20–30 sekund** i oddychaj spokojnie.",
            "Rolowanie może być nieco bolesne, ale **nie powinno powodować ostrego bólu** – to sygnał, by "
            "zmniejszyć nacisk.",
            "Po rolowaniu warto napić się wody – pomaga usunąć produkty przemiany materii uwolnione z tkanek.",
        ]),
        ("h", "Jak rolować poszczególne partie ciała"),
        ("cols", [
            ("Uda (czworogłowe)", [("ul", [
                "Ułóż się przodem na podłodze, wałek pod udami.",
                "Podpieraj się na przedramionach.",
                "Roluj od bioder do tuż nad kolanami.",
                "Zatrzymaj się w miejscach najbardziej napiętych.",
            ])]),
            ("Pośladki", [("ul", [
                "Usiądź na wałku, oprzyj dłonie za sobą.",
                "Skrzyżuj jedną nogę na drugą (np. prawa na lewą), by pogłębić nacisk.",
                "Roluj wolno po mięśniu pośladkowym, zmieniając strony.",
            ])]),
            ("Łydki", [("ul", [
                "Usiądź, wałek pod łydkami, dłonie za ciałem.",
                "Unieś biodra i przesuwaj się w przód i tył.",
                "Roluj od pięt do dołu podkolanowego.",
            ])]),
            ("Dwugłowe uda (tył uda)", [("ul", [
                "Usiądź na podłodze, wałek pod udami (z tyłu).",
                "Podpieraj się rękami, przesuwaj powoli w przód i tył.",
            ])]),
        ]),
        ("h", "Kiedy się rolować"),
        ("ul", [
            "**Po treningu** – aby rozluźnić mięśnie i przyspieszyć regenerację.",
            "**W dni wolne** – jako element aktywnej regeneracji.",
            "**Przed treningiem** – delikatnie, krócej (10–15 sek. na partię), by pobudzić krążenie.",
        ]),
    ]),
    dict(title="Odżywianie i nawodnienie – paliwo dla regeneracji", blocks=[
        ("p", "Regeneracja to nie tylko sen i odpoczynek, ale też to, **czym karmisz swój organizm.**"),
        ("p", "Po każdym treningu mięśnie potrzebują składników, z których mogą się odbudować, a układ nerwowy – "
              "energii, by wrócić do równowagi. Zbilansowana dieta przyspiesza regenerację, zmniejsza ryzyko "
              "przetrenowania i poprawia adaptację do wysiłku w górach."),
        ("p", "**Podczas przygotowań do wyprawy warto myśleć o jedzeniu** nie jako o diecie, ale jako o narzędziu "
              "treningowym."),
        ("h", "Białko – materiał naprawczy"),
        ("p", "Po wysiłku fizycznym włókna mięśniowe ulegają mikrouszkodzeniom. Białko jest niezbędne, by je "
              "odbudować i wzmocnić."),
        ("ul", [
            "Porcja po treningu: ok. 20–25 g białka (np. jajka, ryba, kurczak, tofu, odżywka białkowa w koktajlu).",
            "Źródła w diecie: jaja, nabiał, chude mięso, rośliny strączkowe, nasiona i orzechy.",
            "W dni nietreningowe również zadbaj o obecność białka w każdym posiłku – wspiera regenerację ciągłą.",
        ]),
        ("p", "**Przykład posiłku potreningowego:** omlet z warzywami + chleb pełnoziarnisty / jogurt naturalny "
              "z owocami i orzechami / koktajl z banana, mleka i odżywki białkowej."),
        ("h", "Węglowodany – energia i odbudowa glikogenu"),
        ("p", "Podczas treningu organizm zużywa zapasy glikogenu (energii zmagazynowanej w mięśniach). Aby "
              "następnego dnia mieć siłę, trzeba je uzupełnić."),
        ("ul", [
            "Najlepiej spożywać węglowodany złożone: kasze, ryż, makaron pełnoziarnisty, owoce, pieczywo żytnie.",
            "Po treningu warto połączyć je z białkiem w proporcji 3:1 (węgle : białko).",
            "W dni regeneracyjne zmniejsz ilość węglowodanów, ale nie eliminuj ich całkowicie – wspierają pracę "
            "układu nerwowego i odporność.",
        ]),
        ("p", "**Przykład:** kasza gryczana + warzywa + jajko sadzone / owsianka z bananem i migdałami po porannym "
              "treningu."),
        ("h", "Tłuszcze – wsparcie dla hormonów"),
        ("p", "Nie unikaj zdrowych tłuszczów – to one wspierają produkcję hormonów odpowiedzialnych za regenerację "
              "(np. testosteron, estrogeny, kortyzol w równowadze)."),
        ("ul", [
            "Sięgaj po: awokado, oliwę z oliwek, orzechy, nasiona, tłuste ryby morskie.",
            "Unikaj tłuszczów trans (fast foody, przetworzona żywność) – spowalniają regenerację i powodują stany zapalne.",
        ]),
        ("h", "Nawodnienie – klucz do regeneracji"),
        ("p", "Woda jest niezbędna do transportu składników odżywczych i usuwania toksyn. Odwodnienie nawet na "
              "poziomie 2% masy ciała może obniżyć wydolność o 10–20%."),
        ("ul", [
            "Pij regularnie, nie tylko podczas treningu – najlepiej małymi łykami przez cały dzień.",
            "Po treningu uzupełnij płyny: ok. 1,5 litra wody na każdy kilogram utracony podczas wysiłku (jeśli się ważysz).",
            "W upalne dni lub przy długich treningach włącz napoje izotoniczne lub wodę z dodatkiem soli i cytryny – "
            "uzupełnią elektrolity.",
        ]),
        ("p", "**Prosty izotonik domowy:** 0,5 l wody + szczypta soli + łyżka miodu + sok z połowy cytryny."),
    ]),
    dict(title="Regeneracja psychiczna – siła zaczyna się w głowie", blocks=[
        ("p", "Trening w górach to nie tylko wyzwanie fizyczne. To również test cierpliwości, odporności "
              "i wewnętrznego spokoju. Zbyt duży stres, brak snu i ciągła presja „muszę zrobić więcej” prowadzą "
              "do przeciążenia układu nerwowego – a ten steruje wszystkim: siłą, koordynacją, regeneracją "
              "i odpornością."),
        ("p", "Regeneracja psychiczna to **umiejętność wyciszenia** – odcięcia się od bodźców, presji i napięcia, "
              "które kumulują się nie tylko w głowie, ale i w ciele. Uspokojony umysł to niższy poziom kortyzolu "
              "(hormonu stresu), a tym samym lepsza odbudowa mięśni i wyższa wydolność."),
        ("h", "Jak dbać o regenerację psychiczną"),
        ("ul", [
            "**Spacer w naturze** – nawet 20–30 minut dziennie obniża poziom stresu, dotlenia i przywraca "
            "równowagę emocjonalną.",
            "**Medytacja lub ćwiczenia oddechowe** – 5–10 minut spokojnych, świadomych oddechów uspokaja układ nerwowy.",
            "**Czas offline** – odłóż telefon, komputer, social media. Daj głowie chwilę ciszy i przestrzeni.",
            "**Dziennik lub notatnik** – zapisanie emocji, myśli i planów porządkuje chaos w głowie.",
            "**Muzyka relaksacyjna lub dźwięki natury** – pomagają obniżyć napięcie po intensywnym dniu.",
        ]),
        ("h", "Dlaczego to ważne w kontekście gór"),
        ("p", "Wyprawa na Kilimandżaro czy inny pięciotysięcznik to nie tylko wytrzymałość fizyczna – to także "
              "odporność psychiczna na zmęczenie, zmianę warunków, brak snu i stres wysokościowy. Regularna "
              "regeneracja mentalna uczy spokoju i uważności, które w górach są bezcenne."),
        ("tip", TIP_GLOWA),
    ]),
    dict(title="Dni bez treningu – inwestycja w postęp", blocks=[
        ("p", "**Dzień bez treningu to nie strata –** to konieczny element planu."),
        ("p", "Właśnie wtedy organizm odbudowuje zapasy energii, naprawia mikrouszkodzenia i wzmacnia układ "
              "nerwowy. Bez tego kolejny trening nie będzie bodźcem rozwojowym, tylko obciążeniem."),
        ("h", "Jak planować odpoczynek"),
        ("ul", [
            "**1–2 dni wolne w tygodniu –** w zależności od intensywności treningów. Wykorzystaj je na lekki "
            "spacer, stretching lub regenerację aktywną.",
            "**Co 4–6 tygodni zaplanuj tydzień deload** – lżejsze treningi (60–70% normalnej objętości), więcej "
            "snu, mniej stresu.",
            "**W dni wolne unikaj nadmiaru bodźców** – to nie czas na nadrabianie pracy, tylko na oddech "
            "i regenerację.",
        ]),
        ("h", "Jak poznać, że potrzebujesz przerwy"),
        ("ul", [
            "czujesz zmęczenie mimo snu,",
            "spada motywacja i koncentracja,",
            "tętno spoczynkowe rośnie,",
            "regeneracja po treningu trwa dłużej niż zwykle.",
        ]),
        ("p", "To sygnały, że układ nerwowy potrzebuje „zresetowania”."),
    ]),
]
