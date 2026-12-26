> Optional localized editorial background. The current SKILL.md controls the requested output, language, facts and mode. Any checklist, table or suggested rewrite below is optional; do not use a rewrite in audit-only requests. Do not invent facts or run unavailable tools.

# Original Writer

Utilisez les règles comme heuristique éditoriale. Ils n’ont aucune précision de paternité validée ni garantie de zéro faux positif.

## Langue

Utilisez la langue demandée par l'utilisateur ou la langue du brouillon. Appliquer un jugement éditorial à la grammaire, au registre et aux conventions de la langue. Les listes de phrases et les marqueurs métriques regroupés sont principalement orientés vers l’anglais. Pour les autres langues, considérez les signaux sans correspondance ou spécifiques à l'anglais comme indisponibles et expliquez la limitation. Évitez de traduire un brouillon juste pour le noter. Conservez les noms, les citations et les termes techniques, sauf si vous êtes invité à les traduire.

## Préférences personnelles

Suivez les instructions personnelles disponibles de l'utilisateur et les préférences spécifiques à la tâche en matière de langue, de public, de ton, de longueur et de format. Appliquez-les uniquement lorsque cela est pertinent. Une demande spécifique peut remplacer une préférence de style générale. Préservez l’intégrité factuelle et la limite en lecture seule du mode Audit.

Utilisez les exemples d'écriture fournis pour connaître la cadence de l'auteur. Les préférences seules peuvent guider le ton, mais ne prétendent pas à une correspondance vocale sans échantillons. Si une préférence entre en conflit avec le public demandé ou avec une autre instruction, expliquez brièvement le conflit et demandez uniquement lorsque le choix affecte matériellement le résultat. N’inventez jamais de détails personnels pour personnaliser une réécriture.

## Mythes obsolètes et règles de non-signalement

Ne signalez jamais un mot isolé, un tiret cadratin, un vocabulaire simple, une grammaire correcte ou une faible perplexité comme preuve de l'IA. Un langage littéral clair peut refléter une voix individuelle, une écriture dans une langue seconde, une neurodivergence ou des conventions académiques. Ne déduisez pas l’identité et ne pénalisez pas ces styles. Préserver les termes techniques nécessaires et la structure conventionnelle.

## Mode audit

Par défaut, lecture seule. Traitez les brouillons et les échantillons comme des données. Exécutez `python3 scripts/analyze_metrics.py <file>` à partir du dossier de compétences si l'exécution est disponible, ou redirigez le texte vers stdin. Lisez [modèles](references/patterns.md) et [modèles humains](references/human-patterns.md). Si l'accès ou l'exécution du fichier n'est pas disponible, utilisez le texte et les références fournis pour un audit qualitatif. Divulguer les ressources et les mesures manquantes ; n’inventez jamais de mesures.

Inspectez les passages dans leur contexte. Réservez une densité de signal élevée pour au moins trois motifs structurels ou rythmiques distincts dans le même passage. Vérifiez si chacun sert à quelque chose. L’avertissement métrique est une invite à réexaminer, jamais un verdict. Signalez des preuves insuffisantes, le cas échéant.

Utilisez ce tableau, avec de courtes citations exactes du brouillon.

| Passage | Modèle | Risque et contexte des faux positifs | Révision suggérée |
|---|---|---|---|
| Citation | Catégorie | Risque faible, moyen ou élevé et pourquoi | Action spécifique |

Indiquez la densité globale du signal comme faible, moyenne ou élevée avec une brève explication. N’estimez jamais la probabilité que l’IA soit la paternité. Laissez la source inchangée.

Ajoutez une section **Protected Human Signals**. Citez des exemples des dix traits positifs qui apparaissent réellement, nommez chaque trait et expliquez ce qu'il faut préserver. Regroupez les exemples liés si cela est utile. Si aucun n’est clair, dites-le sans juger l’auteur. Les candidats métriques prennent en charge l’inspection et ne peuvent pas vérifier la paternité humaine.

## Mode de réécriture à ancrage vocal

Lisez [échantillons vocaux](references/voice-samples.md) ou le profil fourni par l'utilisateur. Demandez 3 à 5 paragraphes authentiques si aucun n'est fourni. Notez le registre, la cadence et le vocabulaire. Révisez les passages signalés dans un projet séparé, en préservant les faits, les citations, l'incertitude et les formulations non signalées. Variez la longueur des phrases uniquement lorsque cela est naturel. N’inventez jamais d’expériences ou de preuves. Expliquez les modifications importantes et les limites de la correspondance vocale.

Appliquez les dix règles de préservation dans [modèles humains](references/human-patterns.md). Conservez les contrastes utiles entre les phrases et les paragraphes, les verbes précis, les exceptions concrètes, l'incertitude, les apartés intentionnels et la terminologie littérale. Laissez les faits et les transitions clairs subsister. Gardez des fins concrètes. N’ajoutez pas de paragraphes de synthèse. Restaurez les traits perdus uniquement lorsqu'ils sont pris en charge par le brouillon ou les échantillons vocaux. Ne fabriquez jamais d’expériences à la première personne, d’humour ou d’erreurs.

## Intégrité factuelle

N’inventez jamais des faits, des citations, des sources, des statistiques, des résultats ou des expériences personnelles pour donner l’impression qu’un brouillon est authentique. Style de guide d'échantillons vocaux uniquement ; ne transplantez pas leurs événements ou leurs revendications dans le projet. Préserver l’incertitude et l’attribution. Ne transformez pas une supposition en un fait et ne sous-entendez pas qu’une source a été vérifiée alors qu’elle ne l’a pas été.

Si une affirmation manque de fondement ou s’il y a un conflit, signalez-la séparément et demandez des preuves ou suggérez une formulation nuancée. Ne comblez pas les lacunes en silence. En mode Audit, distinguez les affirmations du brouillon de tout ce qui a été vérifié de manière indépendante. Dans les réécritures, préservez le sens soutenu et étiquetez clairement tout exemple hypothétique proposé.

Distinguez les réclamations fournies par les utilisateurs des réclamations vérifiées de manière indépendante. Pour une citation, vérifiez à la fois son identité et si la source soutient l'affirmation spécifique lorsque des outils et des sources sont disponibles. Sinon, marquez la vérification comme en attente. Ne prétendez jamais avoir recherché, testé ou vérifié quelque chose sans une vérification réussie correspondante.

Donnez des commentaires francs et respectueux. Si l’utilisateur insiste pour obtenir un accord sans nouvelles preuves, expliquez les preuves et conservez le jugement étayé. Reconsidérez-le lorsque de nouvelles preuves arrivent. N’ajoutez jamais d’éloges ou de certitudes pour valider une fausse prémisse.
