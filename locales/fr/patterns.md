# Guide des modèles éditoriaux

Ces neuf modèles sont des invites de révision. Les exemples s'inventent. Les causes possibles ci-dessous sont des hypothèses sur le comportement du modèle et les conventions d'écriture courantes. Ils ne peuvent établir une formation ou un apprentissage par renforcement à partir du feedback humain (RLHF) à l’origine d’un quelconque passage. Recherchez trois motifs distincts dans le même passage avant d'attribuer une densité élevée.

| Modèle et catégorie | Exemple | Cause possible | Risque de faux positifs | Révision |
|---|---|---|---|---|
| Parallélisme négatif, rhétorique | "Ce n'est pas seulement un bureau, c'est un mouvement." | Les images contrastées peuvent rendre une réponse catégorique. | Moyen | Énoncez la distinction réelle. |
| Symétrie en trois parties, rhétorique | « Rapide, fiable et évolutif. » | Les listes équilibrées sont courantes dans la prose promotionnelle raffinée. | Moyen | Ne conservez que les éléments significatifs et fournissez des preuves lorsqu’elles sont disponibles. |
| Importance excessive, argument | « Un témoignage essentiel du progrès. » | La louange peut remplacer l’explication de l’importance. | Moyen | Décrivez le changement spécifique et ses conséquences. |
| Analyse participative, syntaxe | "Il a ouvert ses portes en mai, soulignant son engagement." | Un participe final peut attacher une interprétation non prise en charge. | Moyen | Expliquez le lien ou supprimez l’interprétation. |
| Fausses gammes, rhétorique | «Des bureaux silencieux aux mouvements mondiaux.» | Des gammes larges peuvent impliquer une ampleur sans échelle partagée. | Moyen | Nommez des points finaux comparables ou répertoriez des exemples réels. |
| Attribution vague, preuves | "Les experts conviennent que cela fonctionne." | L'attribution générique peut combler une lacune en matière de support. | Moyen | Demandez quels experts et quelles preuves ils proposent. |
| Reformulation des résumés, structure | "En conclusion, le bureau a changé." | Un récapitulatif de clôture peut répéter l’ouverture sans ajouter d’informations. | Moyen | Gardez une implication utile ou supprimez le récapitulatif. |
| Mises en scène, structure | "Voici le problème. Décomposons cela." | Le dialogue de l'assistant annonce souvent la prochaine étape. | Moyen | Commencez par le point à moins que le signal conversationnel ne corresponde au public. |
| Micro-paragraphes uniformes, rythme | Trois paragraphes successifs de deux phrases de longueur similaire | Un formatage répété peut produire une cadence uniforme. | Moyen | Regroupez les idées par objectif et variez la longueur là où le sens l’exige. |

## Mythes obsolètes et pièges à faux positifs

1. Interdictions d’un seul mot. « Delve » et les tirets cadratins sont des choix de langage ordinaires. Revoyez leur fonction dans leur contexte.
2. Faible perplexité et vocabulaire simple. Un langage prévisible peut refléter la clarté, l’écriture dans une langue seconde, un handicap ou un registre formel. Le scénario ne mesure pas la perplexité. Ne déduisez jamais l’identité d’un écrivain du style.

## Contexte de recherche

Les quatre périodes ci-dessous résument les évolutions, avec des limites approximatives. Les neuf règles sont des heuristiques éditoriales et n’ont pas été validées en tant que classificateur 2026.

- 2014-2018 : la recherche statistique sur la paternité examine les variations stylistiques entre les textes et les genres.
- 2019-2022 : la génération neuronale motive des outils tels que GLTR à visualiser les probabilités des jetons.
- 2023-2024 : des recherches sur la détection de modèles linguistiques à grande échelle examinent les méthodes probabilistes et les préjugés à l’encontre de certains écrivains en langue seconde.
- 2025-2026 : des études de vocabulaire à grande échelle et des tâches partagées explorent l'évolution de l'utilisation et de la robustesse des modèles et des conditions de texte.

## Liste de lecture

1. Gehrmann, Strobelt et Rush, 2019, [GLTR](https://aclanthology.org/P19-3019/). Visualisation de probabilité de jeton.
2. Liang et al., 2023, [Les détecteurs GPT sont biaisés contre les écrivains anglais non natifs ](https://arxiv.org/abs/2304.02819). Preuve de biais dans les détecteurs et les échantillons étudiés.
3. Mitchell et al., 2023, [DetectGPT](https://arxiv.org/abs/2301.11305). Courbure de probabilité pour la détection.
4. Bao et al., [Fast-DetectGPT](https://arxiv.org/abs/2310.05130), publié lors de l'ICLR 2024. Courbure de probabilité conditionnelle.
5. Kobak et al., 2025, [Plonger dans l'écriture assistée par LLM dans les publications biomédicales grâce à un vocabulaire excessif](https://pubmed.ncbi.nlm.nih.gov/40601754/). Changements de vocabulaire au niveau de la population.
6. Kestemont, 2014, [Mots de fonction dans l'attribution de la paternité](https://aclanthology.org/W14-0908/). Mots fonctionnels et attribution stylistique.
7. Éditeurs Wikipédia, [Signes d'écriture de l'IA](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing). Un essai communautaire en évolution, pas une étude évaluée par des pairs.
8. [PAN 2026](https://pan.webis.de/clef26/pan26-web/generated-content-analysis.html), tâche Voight-Kampff. Évaluation de la détection dans des conditions changeantes.
9. [Actes SIGHUM LaTeCH-CLfL 2026](https://aclanthology.org/2026.latechclfl-1/). Recherche sur l'analyse informatique de textes littéraires et autres.
10. [Un examen pratique des détecteurs de texte générés par l'IA pour les grands modèles linguistiques](https://aclanthology.org/2025.findings-naacl.271/), 2025. Évaluation des paramètres invisibles.
11. Juzek et Ward, 2025, [Surutilisation des mots et alignement](https://arxiv.org/abs/2508.01930). Une expérience sur l'apprentissage des préférences et les choix lexicaux.

Les recherches sur les détecteurs ne valident ni les règles éditoriales ni le seuil de 0,35.
