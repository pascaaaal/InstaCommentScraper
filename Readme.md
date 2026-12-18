# BadKap Incident

_Thanks to Claude for the coding_
The Bad Cap Incident is was on the 28th october 2026. A 14-year old found dead in a collection basin of a water slide. On the 30th of october, the zdf heute instagram account [posted about it](https://www.instagram.com/p/DgXpTi-m4s4).

## This Repo

In this repo a python script is scraping the comments of this post. The implication of the following data is that the admins of the account have not deleted any comments. The guidelines for zdf state that [insults, violence, pornographic, etc. comments will be removed](https://www.zdf.de/netiquette-114).
The data is scraped with selenium as this [repo](https://github.com/AgiMaulana/instagram-comments-scraper) describes. The scraped files are saved in a csv for the analysis later.
For the topic analysis, the [R stm package](https://cran.r-project.org/web/packages/stm/index.html) is used. I start with 5 topics and maybe go a bit up and down. I'll play a bit around fit it to find out what works best.

## Results

The plots are exported by [analysis.Rmd](analysis.Rmd) into [figures/](figures/) every time the report is knitted. Each topic has the same colour in all of them.

### Stop words

Here are the stop words I used:
"sein", "haben", "werden", "können", "müssen", "sollen", "wollen", "dürfen",
"geben", "machen", "gehen", "kommen", "sagen", "sehen", "lassen", "finden",
"denken", "glauben", "wissen", "naja", "nen", "grad", "ander", "letzt", "gut", "mal", "wirklich", "ganz", "genau", "tun", "passieren"

And some that just appear often:
"rutsche", "rutschen", "rutsch", "wasserrutsche", "bad", "wasser"

### Topic shares

How much of the discussion each topic takes up on average, labelled with its three most distinctive (FREX) words.

![Topic shares](figures/summary-plot-1.png)

Taken the table below, you can see that topic 1 and 4 are more likely to be comments. Topic 2, 5 and 3 are more common in replies.

### Sample comments per topic

The five most typical comments of each of the 5 topics (stm's `findThoughts`), largest topic first. Long comments are shortened.

**Reply** and **Likes** are the coefficients from `estimateEffect`: how much the topic's share changes in a reply compared with a top-level comment, and per step of `log(1 + likes)`. Positive means the topic is more common in replies or in comments with more likes. Significance: \* p < .05, \*\* p < .01, \*\*\* p < .001.

| Topic       | Top words                       | Share | Reply        | Likes    | Sample comment                                                                                                                                                                                                                                                                            |
| ----------- | ------------------------------- | ----- | ------------ | -------- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **Topic 2** | ertrinken, frage, mensch        | 22%   | +0.069\*     | +0.022\* | Auch ausgezeichnete Schwimmer können ertrinken. Zudem stellt sich die Frage: Wo war das Aufsichtspersonal? Wo waren die Betreuer? Und an welcher Stelle wird überhaupt erwähnt, dass die betreffende Person nicht schwimmen konnte? Ein plötzlich auftretender Muskelkrampf, eine akute … |
|             |                                 |       |              |          | Sooooo nicht der Moment über gender rollen zu sprechen…. In dem Fall ist es halt so gewesen, dass die MUTTER nicht aufgepasst hat. Das ändert nichts an den Fakten. Wenns dich ankotzt, Halt einfach dein Maul, weil du zu diesem tragischen Thema nichts besseres zu tun hast, außer …   |
|             |                                 |       |              |          | Die besagte Rutsche kommt mir auch bei jedem Besuch fragwürdig hinsichtlich der Sicherheitsmaßnahmen vor. Das "Wild" in Wildwasserrutsche wird da nämlich echt groß geschrieben - hatte fast jedes Mal das Gefühl, in den Zwischenbecken fast zu ertrinken wenn man unglücklich …         |
|             |                                 |       |              |          | 1. es wird doch ermittelt. Kann man aber auch im Text lesen. 2. natürlich werden Bäder und Rutschen überprüft. Regelmässig und mit festen Vorschriften. Sonst gäbe es keine Betriebserlaubnis. 3. niemand weiß aktuell wie es zu diesem tragischen und furchtbaren Fall kam. Daher sind … |
|             |                                 |       |              |          | Die Lese- und Medienkompetenz der durchschnittlichen Person, die hier Kommentare verfassen, sind auf jeden Fall unteres Gala- oder Bild-Niveau. Hauptsache erstmal ohne weitere Informationen empören und Zusammenhänge halluzinieren, wo keine sind. Wobei die tendenziöse …             |
| **Topic 3** | jahr, gefährlich, schwester     | 21%   | +0.078\*     | -0.005   | Das Freibad müsste vom Ordnungsamt bzw Bauaufsicht umgehend gesperrt werden. Der Junge ist in einem Zwischenbecken gefunden worden, was für ungeübte bzw nicht standfeste Schwimmer, gefährlich werden kann. Hier mal ein Auszug via ChatGBT 🗣️"Obwohl die Strömung selbst keinen …       |
|             |                                 |       |              |          | ich bin da schon oft drin gerutscht vor vielen Jahren und die Rutsche hat ordentlich Wasserfluss und Sog. Am Ende der Rutsche kam es mal mit meiner Schwester zu einer super gefährlichen Situation weil sie sich durch den Sog nicht mehr befreien konnte. Das ist definitiv nicht …     |
|             |                                 |       |              |          | same. Wir sind die oft als Teenager gerutscht und als meine Schwester dann mitkam als sie so vllt 10-12 war (weiß nciht mehr exakt) kam es zu einer ziemlich gefährlichen Situation wo sie am ende der Rutsche von der krassen Strömung runter gedrückt wurde und sich nicht selbst …     |
|             |                                 |       |              |          | das ist eine Wildwasserrutsche mit zwei Zwischenbecken ohne Strömung. An der Aufteilung zwischen Rutsche und Zwischenbecken gibts einen ziemlich üblen Sog. Da hatte ich als Jugendlicher auch mal ziemliche Probleme wieder raus zu kommen.                                              |
|             |                                 |       |              |          | Ok ich kenne dieses Bad und das Ende der Wildwasserrutsche ist ziemlich gefährlich. Meine Schwester ging dort mal fest weil das Wasser mit soviel Druck aus der Rutsche kommt das es einen an das Ende das Becken drückt. Und dort wallt sich das Wasser auf höher als die flache Höhe …  |
| **Topic 5** | schuld, personal, ähnlich       | 20%   | +0.075\*     | -0.006   | Dazu wird mit Sicherheit ermittelt und das Ergebnis dazu ist natürlich noch offen. Fakt ist aber natürlich auch, dass die Bademeister nicht immer überall gleichzeitig sein können. Leider halten sich auch nicht alle Badegäste an klare Regeln und eindeutige Beschilderung und …       |
|             |                                 |       |              |          | So einfach ist das nicht. In einem solchen Bad muss der Betrieb vom Personal überwacht werden. Daher sollte man die polizeiliche Untersuchung abwarten, ob es Versäumnisse des Personals, lückenhafte Aufsichtspläne oder andere, möglicherweise vermeidbare Gründe gab, die zu diesem …  |
|             |                                 |       |              |          | Jaa da hast du Recht. Das wissen wir nicht. Das habe ich eher geschrieben, weil immer wieder erwähnt wird, dass der Junge sich sicherlich nicht an die Regeln gehalten hat. Ich wollte damit eher aussagen: ja, das kann eventuell sein. Das ist aber normal und das sollte auch …        |
|             |                                 |       |              |          | genauso wenig sollte das für dich der Moment sein, Leute im Internet zu beleidigen. Der Kommentator, auf den ich mich ursprünglich bezogen hatte, hat dies auch schon mit einer ähnlichen Passivaggressivität angemerkt. Ich finde im Zusammenhang dieses Posts durchaus wichtig darauf … |
|             |                                 |       |              |          | Mir ist als etwas älteres Kind (ich denke, ich war 11) auch so etwas ähnliches passiert. Ich bin gerutscht und dachte, ich müsste auf dem Rücken mit dem Kopf voraus rutschen. Auf halbem Weg fand ich das dann doch nicht mehr so cool und beim Versuch mich aufzusetzen bin ich einer … |
| **Topic 1** | emojitrauer, heftig, angehörige | 20%   | -0.153\*\*\* | -0.013   | Furchtbar. Der Junge tut mir so leid, auch die Eltern. Was für eine Tragödie. Es bringt aber nichts hier irgendwelche Mutmaßungen anzustellen über diese Rutsche. Solche wildwasserrutschen sind nicht meins, hab mir auch schon weh getan da darin, am Knöchel. Ich nutze sie seitdem …  |
|             |                                 |       |              |          | Liebe betroffene Eltern, ich möchte mein tiefes Beileid aussprechen. Euer Verlust ist unvergleichlich. 😢😢😢                                                                                                                                                                             |
|             |                                 |       |              |          | Was genau ist denn passiert? Hat er sich den Kopf gestoßen oder war es vielleicht ein Herzinfarkt? Mein herzliches Beileid an die Familie und alle Angehörigen. Möge Gott euch in dieser schweren Zeit viel Kraft geben. 🖤😔                                                             |
|             |                                 |       |              |          | Mein Mitgefühl gilt den Angehörigen. Ich frage mich, wie kann so etwas passieren? Konnte der Junge nicht schwimmen? Es ist sehr traurig 😢                                                                                                                                                |
|             |                                 |       |              |          | Mein herzliches Beileid an die Angehörigen 🙏🏻🥺 viel Kraft!                                                                                                                                                                                                                               |
| **Topic 4** | klein, seepferdchen, erzählen   | 17%   | -0.070\*     | +0.002   | Als Badeaufsicht in einem ziemlich gut beaufsichtigten Freibad (nämlich: Badeaufsicht sogar an der kleinen Rutsche) muss ich sagen, wenn ich als Besucherin in andere Bäder gehe, fällt mir immer wieder auf, dass bestimmte Becken und vor allem Rutschen gar nicht gut beaufsichtigt …  |
|             |                                 |       |              |          | Was in der Regel passiert ist das zu viel Kinder ohne genügend räumlichen und zeitlichen Abstand hintereinander rutschen. Falls es eine Ampel gibt wird sie oft ignoriert . Eigentlich müssten eine sicherheitskraft am Eingang der Rutsche arbeiten und das kontrollieren ist mir als …  |
|             |                                 |       |              |          | Bin als Kind auch mal in der Warteschleuse vor dem Rutschen unter die Reifen gefallen. Ich war so leicht und die nach rückenden haben mich quasi nach oben geschoben. Das war so voll und dicht an dicht, dass ich mit aller Kraft unter Wasser einen Reifen mit Kind zur Seite …         |
|             |                                 |       |              |          | früher gab es auch keine Handys und co und Eltern haben sich um ihre Kinder gekümmert.Die anderen beiden Kinder waren klein und sind ertrunken.Brauche dir als Badeaufsicht sicher nicht erzählen das dies nur möglich ist ,wenn man nicht bei seinen Kindern ist                         |
|             |                                 |       |              |          | Mein Beileid den Hinterbliebenen. Wie können in dem Bad innerhalb so kurzer Zeit so viele Kinder sterben? Was ist denn da los?                                                                                                                                                            |

### Topics in replies vs. top-level comments

How much larger a topic's share is in replies than in top-level comments, with 95% intervals. Dots right of the dashed line are more typical for replies.

![Reply minus top-level comment](figures/effects-type-1.png)

### Topics and likes

Expected topic share depending on the number of likes a comment received (logarithmic axis), with 95% intervals. A rising line means comments on this topic get more likes.

![Topic share by likes](figures/effects-likes-1.png)

### Model diagnostics

Choosing the number of topics: held-out likelihood, residuals, semantic coherence and lower bound for K = 3 to 10.

![searchK diagnostics](figures/searchk-1.png)

Quality per topic: coherence (top words appear together) against exclusivity (top words are specific to the topic).

![Topic quality](figures/quality-1.png)

Stability: 20 models fitted from random starts. If they reach similar coherence and exclusivity, the topics are not an artefact of the starting point.

![Stability check](figures/stability-1.png)
