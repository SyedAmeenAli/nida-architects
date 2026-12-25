# Nīḍa

A site for an imagined architecture studio that draws with shade. Three buildings, each read in a different way.

**Live: https://nida-architects.vercel.app**

| ![Clinic without signs](preview/1-clinic.jpg) | ![Noon House](preview/2-noon-house.jpg) |
| --- | --- |
| ![Dug library](preview/3-library.jpg) | ![The letter page](preview/4-letter.jpg) |

    npm install
    npm run build   # src -> site
    npm start       # http://localhost:4180

- `src/config.js`: put the studio's email address here, then build again.
- `src/copy.js`, `src/index.html`: the words.
- `model/`: the buildings, made in Blender. The site's 3D and the photos come from the same model.
- `site/`: the finished site. It is static and can be put on any host.
- `site/plain.html`: the whole site as plain words and pictures.

The photos were made with ChatGPT from the model, then laid back onto it. The buildings are proposals, not built work.

The full-size photo originals are not in this repository. The fonts are Anybody, Familjen Grotesk and Anek, under the SIL Open Font License (`site/fonts/LICENSE.txt`).
