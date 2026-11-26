# Scheda dei risultati verificati

**Stato al 26 novembre 2026:** nota di verifica assistita da IA, non sottoposta
a revisione specialistica indipendente e non formalizzata in un proof assistant.

- **Oggetto:** Congettura 6.7 di Eğecioğlu–Iršič, *Fibonacci-run graphs II:
  Degree sequences* (2021), [fonte DOI](https://doi.org/10.1016/j.dam.2021.05.018),
  [PDF originale](https://sites.cs.ucsb.edu/~omer/DOWNLOADABLE/Fibonacci-run_Graphs_II_21.pdf), p. 66.
- **Risultato esatto:** con il denominatore stampato, il numeratore del caso
  $k=2$ ha grado 13 anziché 19. Il calcolo deriva da un esempio già contenuto
  nell'articolo.
- **Risultato generale dimostrato:** assumendo il Teorema 6.1 pubblicato,
  $\deg((1-t^2)^{k+1}F_k)=\lfloor11k/2\rfloor+2$ per ogni $k\ge1$.
  Con esponente $2k+2$ si recuperano i gradi pubblicati.
- **Controlli finiti:** tutti i conteggi dei gradi per $1\le n\le20$;
  calcoli simbolici per $1\le k\le40$; 20 test automatici, compresi controlli
  con algoritmi diversi e verifiche che restano attive con Python `-O`.
- **Interpretazione:** probabile incongruenza di normalizzazione; intenzione
  degli autori non confermata. Una lettura del grado come solo limite
  superiore non viene confutata dal calcolo.
- **Novità:** non accertata. Non è dimostrato che nessuno o nessun'altra IA
  abbia già eseguito questa analisi. La ricerca di precedenti è documentata
  con limiti espliciti.
- **Pubblicazione:** [repository pubblica](https://github.com/masomo88/fibonacci-run-degree-audit);
  [GitHub Actions](https://github.com/masomo88/fibonacci-run-degree-audit/actions/runs/45832615801)
  completato con successo su Python 3.11 e 3.13 (20 test per versione,
  riproduzione esatta dei dati).

Materiale verificabile nel pacchetto:
[README](../README.md), [prova](../PROOF.md),
[ricerca dei precedenti](PRIOR_ART.md), [verifiche](VERIFICATION.md),
[assistenza IA](AI_ASSISTANCE.md), [evidenza JSON](../data/verified-results.json).

La scheda riporta fatti e limiti; non costituisce una bozza di post.
