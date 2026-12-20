### Notizen
- Apollo guidance computer
- Computer für die navigation bei den Apollo Raumflügen

### Text:

#### Der Apollo Guidance Computer
Für die Apollo-Missionen der NASA wurden die damals fortschrittlichste Computersysteme entwickelt das die Informatik bis dahin kannte. In dieser Arbeit geht es um den Bordcomputer Apollo Guidance Computer (AGC). Der Apollo Guidance Computer hatte die besondere Anforderung kleiner zu sein als alle bis dahin erhältliche Computer. Bei der Navigation und Steuerung des Apollo-Raumschiffs und der Mondlandefähre spielte dieser Computer eine sehr wichtige Rolle. Besonders wichtig war er bei der Mondlandung, da eine sichere Landung auf der Mondoberfläche viele mathematische Berechnungen erforderten.
Entwickelt wurde der AGC in Zusammenarbeit von dem Massachusetts Institute of Techonology (MIT) und der NASA. Für damalige Verhältnisse war er ein technisch sehr fortschrittlicher Computer. Im Vergleich zu heutigen Computern verfügte er jedoch über eine sehr geringe Rechenleistung und eine stark begrenzten Speicherkapazität. Trotzt dieser Einschränkungen konnte  er die erforderten Berechnungen in Millisekunden (also Echtzeit) ausführen. Dazu gehörten unter anderem die Bestimmung der Position, der Geschwindigkeit und der Flugrichtung des Raumschiffs. Der Computer wurde außerdem über eine spezielle Benutzeroberfläche namens DSKY (Display and Keyboard) bedient (**BILD**). Über diese Anzeige konnten die Astronauten Zahlen und Befehle eingeben sowie wichtige Informationen abrufen. Während der Apollo-11-Mission kam es beim Landeanflug zu mehreren Computeralarmen. Diese endstanden, weil der Computer mit zusätzlichen Aufgaben belastet wurde. Da das Betriebssystem wichtige Aufgaben priorisieren konnte, wurden die entscheidenden Navigations- und Steuerfunktionen weiterhin ausgeführt. Die Landung konnte dadurch fortgesetzt werden. Der Apollo Guidance Computer zeigt, wie wichtig Mathematik und Informatik für die Raumfahrt sind. Ohne die kontinuierlichen Berechnungen von Geschwindigkeit, Position und Flugbahn wäre eine präzise Steuerung der Mondlandefähre kaum möglich gewesen.
#### Speichertechnologien
Der Apollo Guidance Computer verfügte über zwei unterschiedliche Speicherarten: den Core Rope Memory und den Erasable Core Memory. Der Core Rope Memory diente als Festwertspeicher, in dem die Programme dauerhaft gespeichert wurden. Die Informationen wurden dabei durch die Anordnung von Drähten an kleinen magnetischen Kernen dargestellt. Dieser Speicher konnte während des Betriebs nicht verändert werden. Der Erasable Core Memory hingegen war der Arbeitspeicher des Computers. Dort wurden veränderliche Daten und Zwischenergebnisse gespeichert. Die Informationen wurden mithilfe magnetisieret Ferritringe gespeichert, die jeweils eine 0 oder eine 1 darstellen konnten. Insgesamt verfügte der AGC über 72 KiB Festwertspeicher und 4 KiB Arbeitspeicher. Ein heutiger Computer hat normalerweise zwischen 16 und 32 Gigabyte Arbeitspeicher. Das sind 4/8 Millionen mal so viel wie im AGC.
Trotzt dieser enormen Limitierungen schafften es die Wissenschaftler vom MIT, den vorhandenen Speicher möglichst effizient zu nutzen. Durch eine optimierte Programmierung konnten wichtige Berechnungen und Programme platzsparend gespeichert und ausgeführt werden. So war es möglich, trotz des geringen Speichers alle wichtigen Aufgaben der Mondlandung zu bewältigen.
#### Programmierung und Software
Die Software des Apollo Guidance Computers wurde hauptsächlich in einer speziellen Programmiersprache namens AGC Assembly entwickelt. Diese ist sehr hardware-nah. Das bedeuted das die Programmiersprache es erlaubt die einelnen Computerkomponenten genau zu steuern. Das ermöglichte es, dem Computer sehr genaue Befehle zu geben und seine begrenzten Ressourcen effizient zu nutzen. Zum Beispiel wurden die Programme um die Flugbahn zu berechnen, Navigationsdaten zu verarbeiten und die Steuerung der Mondlandefähre zu unterstützen alle neu in dieser Programmiersprache entwickelt.
Eine besondere Eigenschaft der Betriebssystemsoftware war die schon gennante Priorisierung verschiedener Aufgaben. Dabei wurden kritische Berechnungen welche jeweils als nächstes gebraucht wurden, bevorzugt ausgeführt, während weniger wichtige Aufgaben bei hoher Auslastung unterbrochen werden konnten. Diese Fähigkeit war neu und unterschied sich zur bis dahin üblichen starren abarbeitung von Programmcode welcher nicht flexibel während der abarbeitung umpriorisiert werden konnte. Die Arbeitspeicherkapazität wurde dadurch deutlich effizienter genutzt. Wie wichtig dieses System war, zeigte sich während der Apollo-11-Mission, denn beim Landeanflug von Apollo-11 kam es zu mehreren Überlastungsalarmen, da der Computer mehr Aufgaben gleichzeitig bearbeiten sollte, als seine Kapazität eigentlich zuließ. Durch die Priorisierung konnte er jedoch die wichtigsten Aufgaben weiterhin ausführen, sodass die Mondlandung erfolgreich fortgesetzt werden konnte.
#### Mathematische Grundlagen
Die mathematischen Grundlagen, auf welchen der Apollo Guidance Computer (AGC) basiert, sind ein wesentlicher Bestandteil der Navigation und Steuerung des Apollo-Raumschiffs. Da für die sicher Durchführung der Mondlandung, der Computer ständig die aktuelle Position, Geschwindigkeit und Flugrichtung der Mondlandefähre berechnen musste, mussten die folgenden mathematischen Verfahren angewendet werden.
- Eine wichtige Grundlage bildete die Vektorrechnung. Mit ihrer Hilfe konnten Bewegungen und Richtungen im dreidimensionalen Raum beschrieben werden. Dabei wird beispielsweise die Geschwindigkeit nicht nur durch einen Zahlenwert, sondern auch durch eine Richtung angegeben. Dadurch konnte der Computer bestimmen, in welche Richtung sich die Mondlandefähre bewegte und wie ihre Flugbahn verändert werden musste.
- Eine weitere wichtige Grundlage waren Differentialgleichungen. Diese beschreiben, wie sich physikalische Größen wie Geschwindigkeit und Position im Laufe der Zeit verändern. Da die Bewegung eines Raumschiffs durch Kräfte wie die Gravitation und den Schub des Triebwerks beeinflusst wird, mussten diese Veränderungen kontinuierlich berechnet werden.
Da der Apollo Guidance Computer nur über eine begrenzte Rechenleistung verfügte, konnten nicht alle Berechnungen beliebig genau oder aufwendig durchgeführt werden. Stattdessen mussten effiziente mathematische Verfahren verwendet werden, die möglichst wenig Rechenleistung und Speicher benötigten.
Im Folgenden werden die wichtigsten physikalischen und mathematischen Grundlagen erläutert, die für die Berechnung einer Mondlandung notwendig sind.

##### Geschwindigkeit und Beschleunigung
Eine der wichtigsten Größen bei der Steuerung einer Mondlandefähre ist die Geschwindigkeit. Sie beschreibt, wie schnell sich ein Objekt innerhalb einer bestimmten Zeit bewegt. Die durchschnittliche Geschwindigkeit lässt sich mit folgender Formel berechnen:
v=s/t
Dabei steht v für die Geschwindigkeit, s für die zurückgelegte Strecke und t für die benötigte Zeit.
Neben der Geschwindigkeit spielt auch die Beschleunigung eine wichtige Rolle. Sie beschreibt, wie stark sich die Geschwindigkeit eines Objekts innerhalb einer bestimmten Zeit verändert. Die Beschleunigung wird mit folgender Formel berechnet:

a=Δv/Δt

Dabei bezeichnet Δv die Änderung der Geschwindigkeit und Δt die dafür benötigte Zeit.
Während des Landeanflugs muss die Mondlandefähre ihre Geschwindigkeit kontinuierlich verringern. Dafür werden die Triebwerke eingesetzt, die eine Beschleunigung entgegen der Bewegungsrichtung erzeugen. Durch diese gezielte Veränderung der Geschwindigkeit kann die Landefähre kontrolliert abbremsen.
Für den Apollo Guidance Computer war es deshalb notwendig, Geschwindigkeit und Beschleunigung regelmäßig neu zu berechnen. Nur so konnte die Flugbahn der Mondlandefähre ausreichend genau kontrolliert werden.
##### Gravitation
Eine weitere wichtige physikalische Grundlage einer Mondlandung ist die Gravitation. Sie beschreibt die gegenseitige Anziehungskraft zwischen Körpern mit Masse. Auf der Mondoberfläche beträgt die Fallbeschleunigung ungefähr 1,62 m/s². Das entspricht etwa einem Sechstel der Fallbeschleunigung auf der Erde.
Die Gewichtskraft eines Körpers lässt sich mit folgender Formel berechnen:

FG=m⋅g

Dabei steht FG für die Gravitationskraft, m für die Masse des Körpers und g für die Fallbeschleunigung.
Bei einer Mondlandung wirkt die Gravitation ständig auf die Mondlandefähre. Ohne den Einsatz der Triebwerke würde sie dadurch immer weiter beschleunigt werden und schließlich mit hoher Geschwindigkeit auf der Mondoberfläche aufprallen.
Der Computer musste deshalb die Gravitationsbeschleunigung bei seinen Berechnungen berücksichtigen. Zusammen mit der Beschleunigung durch die Triebwerke konnte daraus die tatsächliche Bewegung der Mondlandefähre bestimmt werden.
Im Vergleich zur Erde ist die geringere Gravitation auf dem Mond ein Vorteil, da weniger Kraft benötigt wird, um die Bewegung der Landefähre zu beeinflussen. Trotzdem ist eine genaue Steuerung notwendig, um eine sichere Landung zu gewährleisten.
##### Bewegungsgleichungen
Um die Bewegung der Mondlandefähre mathematisch beschreiben zu können, müssen Geschwindigkeit, Beschleunigung und Position miteinander in Verbindung gebracht werden. Dafür werden sogenannte Bewegungsgleichungen verwendet.
Die Position eines Objekts verändert sich abhängig von seiner Geschwindigkeit. Gleichzeitig wird die Geschwindigkeit durch die wirkende Beschleunigung beeinflusst.
Bei einer konstanten Beschleunigung können die folgenden Gleichungen verwendet werden:
Berechnung der Geschwindigkeit:

v(t)=v0+a⋅t

Berechnung der Position:

s(t)=s0+v0⋅t+1/2a⋅t²

Dabei stehen v0 und s0 für die Anfangsgeschwindigkeit und Anfangsposition. Die Variable a beschreibt die konstante Beschleunigung und t die vergangene Zeit.
Diese Gleichungen ermöglichen es, die zukünftige Position und Geschwindigkeit eines Objekts vorherzusagen. Bei einer Mondlandung sind sie besonders wichtig, um zu bestimmen, wie lange die Landefähre noch benötigt, bis sie die Mondoberfläche erreicht.
In der Realität verändert sich die Beschleunigung während des Landeanflugs jedoch ständig, da die Triebwerksleistung angepasst wird. Deshalb reichen die Gleichungen für konstante Beschleunigung allein nicht aus. Stattdessen müssen die Berechnungen regelmäßig mit neuen Werten wiederholt werden.
##### Numerische Berechnungen und Euler-Verfahren
Da sich die Beschleunigung während einer Mondlandung ständig verändern kann, müssen die Bewegungsgleichungen auch für wechselnde Bedingungen angewendet werden. Dafür eignen sich numerische Berechnungsverfahren.
Ein bekanntes Verfahren ist das Euler-Verfahren. Es ermöglicht, Differentialgleichungen näherungsweise zu lösen, indem die Zeit in viele kleine Abschnitte unterteilt wird. Für jeden dieser Abschnitte werden Geschwindigkeit und Position neu berechnet.
Die Berechnung erfolgt dabei schrittweise:
1. Berechnung der neuen Geschwindigkeit

vneu=valt+a⋅Δt

2. Berechnung der neuen Position

sneu=salt+valt⋅Δt

Dabei bezeichnet Δt die Länge eines einzelnen Zeitschritts.
Je kleiner die Zeitschritte gewählt werden, desto genauer kann die tatsächliche Bewegung angenähert werden. Allerdings steigt dadurch auch die Anzahl der notwendigen Berechnungen.
Das Euler-Verfahren eignet sich besonders gut für eine vereinfachte Simulation einer Mondlandung, da es leicht zu verstehen und mit einer Programmiersprache wie Python umzusetzen ist.
Auch in meiner eigenen Mondlandungssimulation wird dieses Verfahren verwendet. Dabei werden in jedem Simulationsschritt die Geschwindigkeit und die Position der Mondlandefähre anhand der aktuellen Beschleunigung neu berechnet. Dadurch kann die Bewegung während des Landeanflugs realistisch dargestellt werden.
