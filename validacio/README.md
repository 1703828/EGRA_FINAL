# Validació (secció 5.4 de l'article)

Scripts que comproven el programa contra càlculs independents i amb el programa real (finestra amagada). Són els
que cita l'apartat 5.4 i l'Apèndix B de l'article. Les tres validacions del model de l'eclipsi (`validar_model.py`,
`comparar_nasa.py` i `validar_ombra.py`) són a `scripts/` (secció 3 del README general).

Tots s'executen des de l'arrel del repositori, amb l'entorn `egra` activat. Escriuen `OK` o `FALLA` a cada
comprovació i acaben amb un resum. Les captures van a `captures/proves/`, que no es puja al Git.

## Càlcul del temps observable

| Script | Què comprova | Execució |
|---|---|---|
| `validar_visibilitat.py` | Contactes de la graella contra el model punt a punt; marge al màxim i hores de visibilitat contra un raig traçat en ECEF; amb `--cnig`, classes al màxim contra la capa d'ombres del CNIG | `python validacio/validar_visibilitat.py data/mdt/peninsula_200m.tif --cnig` |
| `validar_temps_visibilitat.py` | Si els intervals desats conserven les interrupcions (el Sol s'amaga i torna a sortir), contra mostres de 10 s del raig exacte | `python validacio/validar_temps_visibilitat.py` |

## Programa real (finestra amagada)

| Script | Què comprova | Execució |
|---|---|---|
| `prova_mapes.py` | Els mapes durant l'exploració, de la península a la UAB: cobertura, nivell, llegenda i temps per fotograma | `python validacio/prova_mapes.py` |
| `prova_consulta.py` | *Mapa al punt d'observació* contra el raig exacte, i la fila del CSV | `python validacio/prova_consulta.py [UAB] [Cerdanyola]` |
| `prova_navegacio.py` | Una sola càmera: W A S D, E/Q, fletxes, doble clic, G, P i el panell Càmera | `python validacio/prova_navegacio.py` |
| `prova_controls.py` | Límits del cub, ratolí capturat, panell, tecla P i roda | `python validacio/prova_controls.py` |
| `prova_cel.py` | Cel del shader contra el model de la CPU, continuïtat, totalitat a Picos, edificis i temps per fotograma | `python validacio/prova_cel.py` |
| `prova_vegetacio.py` | La vegetació a un lloc nou (Mataró): cada columna és una cel·la de la superfície del càlcul, motius del panell i fotogrames | `python validacio/prova_vegetacio.py [carpeta]` |

`vista_unica.py` no és una prova: són funcions comunes que fan servir les altres per posar la càmera i evitar
descàrregues.

## Notes

- `validar_visibilitat.py` calcula el mapa de la península si no és a `data/cache/` (uns 20 minuts la primera vegada).
- `prova_vegetacio.py` necessita xarxa. S'executa en una carpeta de proves (per defecte, la temporal del sistema)
  amb el codi i les dades fixes enllaçats. Tot el que baixa (relleu, Catastro, LiDAR; uns centenars de MB) va
  allà, i `data/` no es toca. La carpeta es pot esborrar en acabar.
- `prova_navegacio.py` i `prova_controls.py` no baixen relleu, edificis ni LiDAR. Fan servir el que ja hi ha al
  disc (com a mínim la zona del Vallès, `python scripts/descarregar_mdt.py valles`).
- Els scripts es van escriure durant el desenvolupament i s'han adaptat a la versió final del programa sense
  canviar-ne el codi.

## Resultats de l'última execució (14/12/2026, macOS)

Passen sencers `validar_visibilitat.py`, `validar_temps_visibilitat.py`, `prova_navegacio.py`, `prova_controls.py`,
`prova_cel.py` i `prova_vegetacio.py`. Dos scripts donen alguna comprovació per sota de l'objectiu:

- `prova_mapes.py`: 5 de 7 parades superen el 98 % de cobertura; el Vallès a 10 km queda en un 97,9 % (amb el bloc
  de 25 m encara calculant-se) i la UAB a 500 m en un 93,4 %. A les captures el mapa cobreix tot el terreny. La
  mesura compta un píxel com a «sense mapa» quan el color canvia poc en activar-lo, i això també passa on la classe
  fosca del mapa (0–30 %) coincideix amb les ombres de la fotografia aèria.
- `prova_consulta.py`: 17 de 18 punts dins de la tolerància. Un terrat a l'atzar de Cerdanyola difereix 3,8 punts
  (mapa 69,8 %, raig exacte 66,0 %; tolerància 3).
- `validar_visibilitat.py --cnig`: la coincidència de classes amb el CNIG a 200 m és del 82,3 % (objectiu provisional
  del 90 %). El raig exacte confirma el nostre càlcul als 10 desacords revisats.
