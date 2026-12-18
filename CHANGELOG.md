# Changelog / Journal des modifications

Each `## vX.Y.Z` section becomes the GitHub release text and is shown in the app's update window, in the app's language
(see `tools/release_notes.py`). Write both languages before tagging: `### English` first, then `### Français`.
Chaque section `## vX.Y.Z` devient le texte de la release ; l'appli n'affiche que la langue choisie.

## v0.14.1

### English

- Pairs of landscapes: the two photos keep their slices and their rotated photo; the pair only replaces their upright whole photo. (In v0.14.0 the pair replaced all the images of both photos.)

### Français

- Paires de paysages : les deux photos gardent leurs tranches et leur photo pivotée ; la paire ne remplace que leur photo entière « droite ». (En v0.14.0, la paire remplaçait toutes les images des deux photos.)

## v0.14.0

### English

- Two landscapes on one slide: in the Order step, drop a landscape photo on the centre of another (a green "Pair up" frame appears), or select one and click "Pair with the next one" (also in the right-click menu). The two photos are stacked in a single slide of the output format (two 3:2 photos make an exact 3:4 slide), the first on top, with the frame around the slide and a line of the same thickness between them.
- The pair takes the place of the first photo and replaces all the images of both photos. The frame colour follows your usual settings (fixed, or taken from both photos); there is no signature and no blurred background on a pair.
- "Unpair" restores the photos where the pair was; "Swap top / bottom" exchanges them.

### Français

- Deux paysages sur un slide : à l'étape Ordre, déposez une photo paysage au centre d'une autre (un cadre vert « Associer » apparaît), ou sélectionnez-en une et cliquez « Associer avec la suivante » (aussi dans le clic droit). Les deux photos s'empilent dans un seul slide au format de sortie (deux photos 3:2 font un slide 3:4 exact), la première en haut, avec le cadre autour du slide et une ligne de même épaisseur entre elles.
- La paire prend la place de la première photo et remplace toutes les images des deux photos. La couleur du cadre suit vos réglages habituels (fixe, ou tirée des deux photos) ; pas de signature ni de fond flou sur une paire.
- « Dissocier » remet les photos à la place de la paire ; « Inverser haut / bas » les échange.

## v0.13.3

### English

- Blurred background: on a square photo, the signature is now centred on the blurred band at the bottom, like on landscape photos (it used to sit at the bottom right of the sharp photo).

### Français

- Fond flouté : sur une photo carrée, la signature est maintenant centrée sur la bande floutée du bas, comme sur les photos paysage (elle était auparavant en bas à droite de la photo nette).

## v0.13.2

### English

- Adjust step: browsing is much faster. Each image shows as a sharp 1800 px preview (full resolution is only loaded when you zoom in), neighbours are prepared ahead, and the whole carousel is prepared in the background, so each step is nearly instant.
- The carousel shows as many photos as the window can hold: zoom out ("-" or the wheel) to see dozens at once, like a film strip. The zoom you choose is kept when you move to another image.
- Dragging scrolls through the images when the whole image is visible (fitted or zoomed out), and pans the image once you have zoomed in.
- No more flicker or empty slot next to the image when swiping.
- A warning appears when the solid background and the frame have the same colour (the frame can no longer be told apart).

### Français

- Étape Ajustements : le feuilletage est bien plus rapide. Chaque image s'affiche en aperçu net de 1800 px (la pleine résolution n'est chargée que si vous zoomez), les voisines sont préparées d'avance et tout le carrousel est préparé en arrière-plan : chaque pas est quasi instantané.
- Le carrousel montre autant de photos que la fenêtre peut en contenir : dézoomez (« − » ou la molette) pour en voir des dizaines à la fois, comme une pellicule. Le zoom choisi est conservé quand on passe à une autre image.
- Le glisser fait défiler les images quand l'image entière est visible (ajustée ou dézoomée), et déplace l'image une fois que vous avez zoomé.
- Plus de clignotement ni de case vide à côté de l'image en glissant.
- Un avertissement apparaît quand le fond uni et le cadre ont la même couleur (on ne distingue plus le cadre).

## v0.13.1

### English

- New logo: three framed photos, like a carousel. It is the icon of the windows, of the executable and of the installer, and it appears in the app's header.
- Photos step: you can now remove a single photo from the list, with the cross at the end of its row, the Delete key or the "Remove" button. "Clear selection" is now called "Clear all".

### Français

- Nouveau logo : trois photos encadrées, comme un carrousel. C'est l'icône des fenêtres, de l'exécutable et de l'installateur, et il apparaît dans l'en-tête de l'appli.
- Étape Photos : on peut maintenant retirer une seule photo de la liste, avec la croix au bout de sa ligne, la touche Suppr ou le bouton « Retirer ». « Effacer la sélection » s'appelle désormais « Tout effacer ».

## v0.13.0

### English

- The app is now a four-step flow: Photos, Order, Adjust, Export. Use "Previous" and "Next" at the bottom (or click a step at the top); on the last step "Next" becomes "Start processing". The Files and Settings tabs are gone.
- Photos: add your photos, choose the destination folder and the image format.
- Order: the grid, with the "Images produced" column beside it. Select an image and click "Adjust this image" to move on to it.
- Adjust: the full-resolution viewer with the carousel, presets and all frame, colour, background and signature settings.
- Export: a summary of what will be produced, file quality and size, numbering and Google Drive.
- Language, theme and updates moved to a "Preferences" button at the top right.
- The order grid is now centred in the window, and it keeps the selected image when you go back and forth between steps.

### Français

- L'appli est maintenant un flux en quatre étapes : Photos, Ordre, Ajustements, Export. On avance avec « Précédent » et « Suivant » en bas (ou en cliquant une étape en haut) ; à la dernière étape, « Suivant » devient « Lancer le traitement ». Les onglets Fichiers et Réglages disparaissent.
- Photos : ajoutez vos photos, choisissez le dossier de destination et le format des images.
- Ordre : la grille, avec la colonne « Images produites » à côté. Sélectionnez une image et cliquez « Ajuster cette image » pour passer à l'étape suivante sur elle.
- Ajustements : la visionneuse en pleine résolution avec le carrousel, les préréglages et tous les réglages de cadre, de couleurs, de fond et de signature.
- Export : un récapitulatif de ce qui sera produit, la qualité et la taille des fichiers, la numérotation et Google Drive.
- La langue, le thème et les mises à jour passent dans un bouton « Préférences » en haut à droite.
- La grille d'ordre est maintenant centrée dans la fenêtre, et elle garde l'image sélectionnée quand on fait des allers-retours entre les étapes.

## v0.12.0

### English

- "View large" now has a settings panel: frame, colours, background and signature are adjusted live, without going back to the Settings tab. Settings the displayed image does not use are greyed out.
- Per-photo frame colour, with the resulting colour shown and a light fine-tune of hue, saturation and lightness (double-click a slider to reset it).
- New colours taken from the photo: complementary and contrasting. You can choose where the reference colour comes from: dominant colour, edges or average.
- Carousel preview: neighbouring images appear on either side, like an Instagram post. Swipe with the mouse, or use the arrows or the keys. Browsing is fast, and the Crop button is available on crop images.
- With a solid background, the frame now surrounds the whole image, as with a blurred background. This changes the look of images that use a solid (black or white) background.
- For landscapes, the whole photo now comes before the split by default. The two whole-photo images (upright and rotated) can be placed before or after the split, at the end of the carousel, or removed.
- The order grid adds columns when you enlarge the window, and warns beyond Instagram's 20-image limit (numbers turn red). Panoramas can now be cut into up to 20 slices.

### Français

- « Voir en grand » a maintenant un panneau de réglages : cadre, couleurs, fond et signature se règlent en direct, sans retourner dans l'onglet Réglages. Les réglages que l'image affichée n'utilise pas sont grisés.
- Couleur de cadre propre à chaque photo, avec la couleur obtenue affichée et une retouche légère de la teinte, de la saturation et de la clarté (double-clic sur un curseur pour le remettre à zéro).
- Nouvelles couleurs tirées de la photo : complémentaire et de contraste. On choisit d'où vient la couleur de référence : dominante, bords ou moyenne.
- Aperçu carrousel : les images voisines apparaissent de part et d'autre, comme un post Instagram. On les fait défiler à la souris, aux flèches ou au clavier. Le feuilletage est rapide, et le bouton Recadrer est disponible sur les images recadrées.
- Avec un fond uni, le cadre entoure maintenant toute l'image, comme avec un fond flouté. Cela change l'aspect des images à fond uni (noir ou blanc).
- Pour un paysage, la photo entière vient maintenant avant le découpage par défaut. Les deux photos entières (droite et pivotée) se placent avant ou après le découpage, à la fin du carrousel, ou se suppriment.
- La grille d'ordre ajoute des colonnes quand on agrandit la fenêtre, et avertit au-delà des 20 images d'Instagram (numéros en rouge). Un panorama peut être découpé en 20 tranches au maximum.

## v0.11.3

### English

- The update window shows the release notes in the app's language (English or French) instead of both.
- Release notes are written in English and French.

### Français

- La fenêtre de mise à jour affiche les nouveautés dans la langue de l'appli (français ou anglais), et non plus les deux.
- Les notes de version sont écrites en anglais et en français.

## v0.11.2

### English

- The update window now shows what's new as readable plain text, in the app's language.
- Release notes are now written by hand, in English and French.

If you are updating from an older version, the 0.11 highlights also apply:

- Presets: one click sets frame, background, signature, format and size. Four are provided, and "Save as..." keeps your own.
- Colours taken from the photo: the frame and the solid background can use each photo's dominant colour, light or dark.
- Built-in user guide: "Guide" button (or F1), in English and French.
- "Number files" now lives in Settings -> "Generated files".

### Français

- Les nouveautés s'affichent lisiblement dans la fenêtre de mise à jour, dans la langue de l'appli.
- Les notes de chaque version sont désormais écrites à la main, en anglais et en français.

Pour passer d'une version plus ancienne, voir aussi les nouveautés de la 0.11 :

- Préréglages : un clic règle cadre, fond, signature, format et taille. Quatre sont fournis, et « Enregistrer sous… » garde les vôtres.
- Couleurs tirées de la photo : le cadre et le fond uni peuvent prendre la couleur dominante de chaque photo, en version claire ou sombre.
- Guide d'utilisation intégré : bouton « Guide » (ou touche F1), en français et en anglais.
- L'option « Numéroter les fichiers » est maintenant dans Réglages → « Fichiers générés ».

## v0.11.1

### English

- "Number files" moved to Settings -> "Generated files".
- Includes everything from 0.11: presets, colours taken from the photo, built-in guide, reorganised code (same look, same images).

### Français

- « Numéroter les fichiers » passe dans Réglages → « Fichiers générés ».
- Inclut tout ce que la 0.11 apporte : préréglages, couleurs tirées de la photo, guide intégré, code réorganisé (même aspect, mêmes images).

## v0.11.0

### English

- Named presets, frame and background colours taken from the photo, built-in user guide ("Guide" button, F1).
- Code reorganised and project documentation added; the look and the produced images are unchanged.

### Français

- Préréglages nommés, couleurs de cadre et de fond tirées de la photo, guide d'utilisation intégré (bouton « Guide », touche F1).
- Code réorganisé en profondeur et documentation du projet ; l'aspect et les images produites restent identiques.

## v0.10.2

### English

- The app checks for updates at every start.

### Français

- Recherche de mise à jour à chaque démarrage de l'appli.

## v0.10.1

### English

- Code and update-settings cleanup; background settings are greyed out when they do not apply.

### Français

- Nettoyage du code et des réglages de mise à jour ; les réglages de fond sont grisés quand ils ne servent pas.

## v0.10.0

### English

- Output formats 3:4, 4:5, 1:1 and 9:16; width 1080, 1440 or 2048 px.
- A photo already in the output format gets exact dimensions, frame included.

### Français

- Formats de sortie 3:4, 4:5, 1:1 et 9:16, largeur 1080, 1440 ou 2048 px.
- Une photo déjà au format de sortie donne des dimensions exactes, cadre compris.
