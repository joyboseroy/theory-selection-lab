# Source audit: continental drift evidence register

Audit date: 2026-12-19. Method: each candidate primary source was matched against OpenAlex by title, authors and year.

**What a match means.** A match shows that a work with that title, authors and year exists, and gives its DOI. It does NOT show that the paper says what the register's description says. Every row stays `candidate_unverified` until a coder has read the primary source.

## Resolved to a DOI (19 of 28 rows)

| Event | Source | DOI | Open access? |
|---|---|---|---|
| E01 | Wegener 1912, Die Entstehung der Kontinente (matched record is the Geologische Rundschau article; the Petermanns Mitteilungen version was not located) | 10.1007/bf02202896 | Yes, scanned copy at Internet Archive (pre-1923 collection); check it is the right text |
| E05 | Holmes 1931, Radioactivity and Earth movements, Trans. Geol. Soc. Glasgow | 10.1144/transglas.18.3.559 | No |
| E07 | Irving 1956, Palaeomagnetic and palaeoclimatological aspects of polar wandering | 10.1007/bf02629944 | No |
| E11 | Raff and Mason 1961, GSA Bulletin 72, 1267-1270 | 10.1130/0016-7606(1961)72[1267:msotwc]2.0.co;2 | No |
| E12 | Dietz 1961, Nature | 10.1038/190854a0 | No |
| E13 | Hess 1962, History of Ocean Basins (record dated 2015 online; original 1962) | 10.1130/petrologic.1962.599 | No |
| E14 | Cox, Doell, Dalrymple 1963, Nature | 10.1038/1981049a0 | No |
| E15 | Vine and Matthews 1963, Nature | 10.1038/199947a0 | No |
| E16 | Morley and Larochelle 1964, chapter in Geochronology in Canada | 10.3138/9781487586041-007 | No |
| E17 | Backus 1964, Nature | 10.1038/201591a0 | No |
| E18 | Wilson 1965, Nature | 10.1038/207343a0 | No |
| E19 | Bullard, Everett, Smith 1965, Phil. Trans. R. Soc. A | 10.1098/rsta.1965.0020 | No (check Royal Society archive) |
| E20 | Vine and Wilson 1965, Science | 10.1126/science.150.3695.485 | No |
| E21 | Pitman and Heirtzler 1966, Science | 10.1126/science.154.3753.1164 | No |
| E22 | Sykes 1967, JGR | 10.1029/jz072i008p02131 | No |
| E23 | McKenzie and Parker 1967, Nature | 10.1038/2161276a0 | No |
| E24 | Morgan 1968, JGR | 10.1029/jb073i006p01959 | No |
| E25 | Le Pichon 1968, JGR | 10.1029/jb073i012p03661 | No |
| E26 | Isacks, Oliver, Sykes 1968, JGR | 10.1029/jb073i018p05855 | No |

Notes:
- E07 resolves only for Irving. The match for Runcorn 1956 was a different, 1965 paper. The Runcorn paper(s) still need to be identified from a historical account.
- E16: the Morley and Larochelle chapter exists (1964). Whether Morley proposed the interpretation independently and earlier, and whether that was published, is not verified.
- E17: the Backus paper exists. Its content has not been checked against the register description.

## Not resolved (9 rows): coders must find these from historical accounts

| Event | Problem |
|---|---|
| E02 Wegener 1915 book | OpenAlex holds only a 1980 reprint chapter (10.1515/9783112710975-003); the original edition is not in OpenAlex |
| E03a, E03b, E03c 1920s objections | No specific papers identified yet. Take them from the secondary accounts below, with primary citations |
| E03c Jeffreys 1924, The Earth | Book not in OpenAlex |
| E04 1926 symposium | The 1928 volume (van Waterschoot van der Gracht and others) appears only as a Geological Magazine review (10.1017/s0016756800108258), not as the volume itself |
| E06 Du Toit 1937, Our Wandering Continents | Book not in OpenAlex |
| E08 alternative explanations for paleomagnetism | No specific publication identified; delete if none is found |
| E09 Ewing and Heezen / Heezen ridge mapping | The Ewing and Heezen match was a different 1956 chapter (Antarctic submarine geology); the Heezen 1959 paper did not resolve |
| E10 Carey 1958 | Did not resolve |

## Secondary historical accounts (for the `source_secondary` column)

Found in OpenAlex:
- Oreskes 1999, The Rejection of Continental Drift (OUP), 10.1093/oso/9780195117325.001.0001
- Menard 1986, The Ocean of Truth (Princeton UP), 10.1515/9781400854684

Not found as books in OpenAlex, but candidate accounts to look for (existence from memory, unchecked): Frankel, The Continental Drift Controversy (2012); Le Grand, Drifting Continents and Shifting Theories (1988); Glen, The Road to Jaramillo (1982); Hallam, A Revolution in the Earth Sciences (1973). OpenAlex returned only reviews for Le Grand and Hallam.

## What this means for coders

- Only 1 of 28 rows has an open-access copy per OpenAlex. Expect to fetch about 18 papers through a library, interlibrary loan or publisher rental.
- Priority list (core tier): E07, E11, E12, E13, E14, E15, E18, E19, E21, E22, E23.
- The 1920s objections (E03a to E03c) and the incumbent-side events must be built from the secondary accounts and their footnotes, then added to the register.

## Rows added after this audit (E27 to E33, incumbent-side and related)

These were added from bibliographic records on 2026-12-19, and several were then read. For what has been read, see `source_checks.md`. For what is still missing, see `reading_list.md`.

| Event | Source | DOI | Read? |
|---|---|---|---|
| E27 | Simpson 1940, Mammals and land bridges, J. Wash. Acad. Sci. 30, 137-163 | none found | No |
| E28 | Simpson 1943, Mammals and the nature of continents, Am. J. Sci. 241, 1-31 | 10.2475/ajs.241.1.1 | Yes |
| E29 | Willis 1944, Continental drift, ein Maerchen, Am. J. Sci. 242, 509-513 | 10.2475/ajs.242.9.509 | No |
| E30 | Longwell 1944, Some thoughts on the evidence for continental drift, Am. J. Sci. 242, 218-231 | 10.2475/ajs.242.4.218 | Yes |
| E31 | Jeffreys 1964, How soft is the Earth?, Q. J. R. Astron. Soc. 5, 10-22 | none found | No |
| E32 | Barnett 1962 with comment by Jeffreys, Nature 195, 447-448 | 10.1038/195448a0 | Yes |
| E33 | Du Toit 1944, Tertiary mammals and continental drift, Am. J. Sci. 242, 145-163 | not checked | Yes |
