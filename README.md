[![Deploy PROD](https://github.com/MerginMaps/docs/actions/workflows/dist-prod.yml/badge.svg)](https://github.com/MerginMaps/docs/actions/workflows/dist-prod.yml)
[![Status PROD](https://github.com/MerginMaps/docs/actions/workflows/status-prod.yml/badge.svg)](https://github.com/MerginMaps/docs/actions/workflows/status-prod.yml)
[![Deploy DEV](https://github.com/MerginMaps/docs/actions/workflows/dist-dev.yml/badge.svg)](https://github.com/MerginMaps/docs/actions/workflows/dist-dev.yml)
[![Checks](https://github.com/MerginMaps/docs/actions/workflows/checks.yml/badge.svg)](https://github.com/MerginMaps/docs/actions/workflows/checks.yml)

# Mergin Maps Documentation

Source code for documentation hosted on [merginmaps.com/docs](https://merginmaps.com/docs)

- [Staging/Dev deployment](https://dev.merginmaps.com/docs)
- [Production deployment](https://merginmaps.com/docs)

Use GitHub Pull Requests to propose changes, we will review and merge your changes!

- Modify content in [docs/src](./content) folder
- Check official [vuepress documentation](https://vuepress.vuejs.org/)
- Check the [Mergin Maps Documentation Guidelines](https://merginmaps.com/docs/misc/write-docs/)

- [Join our community](https://community.merginmaps.com) and ask questions!

# Development

 - Create Pull Request to `main` branch
 - If you have changed any anchors/deleted pages atc, update REDIRECTS file
 - Add images as `webp`, see [Images](#images) below
 - Core Documentation team will review the Pull Request
 - Request will be merged to main and you can check it on [staging deployment](https://dev.merginmaps.com/docs)
 - After repository is tagged, it is going live on [live](https://merginmaps.com/docs)
 
## Release procedure
 
 - Double check that [staging deployment](https://dev.merginmaps.com/docs) is what you want
 - Create [Docs Release](https://github.com/MerginMaps/docs/releases)
 - Ask sys-admin to manually deploy REDIRECTS to njinx
 - Check that [live](https://merginmaps.com/docs) is what you want and announce the news on the community
 

## Dynamic server (for local development)
To change docs locally, run the server, open `http://localhost:8080/` in your browser and modify markdowns

```bash
cd merginmaps/docs
yarn install
yarn dev
```
You can also spin-up a node Docker container using the provided compose file

```bash
docker compose up mm-docs
```

The minimum required version of Node.js is 18.

## Images

Images in `src/` must be `webp`. Vector graphics stay `svg` and the favicon stays `ico`.

**The easy way: let GitHub convert them.** Add `png`, `jpg` or `gif` images to a branch and link them
as usual, e.g. `![Alt text](./my-image.png "Title")`. When you open a pull request,
the [Convert images to WebP](.github/workflows/convert-images.yml) workflow converts them, updates the
links and adds one commit "Convert images to WebP" to your branch, usually within a couple of minutes.
Images pushed later to the open pull request are converted the same way.
Pull the branch before you continue working locally. Nothing needs to be installed.
If the workflow fails, its summary lists the links it could not update; nothing is changed in that case.

The `Checks` workflow fails if a `png` or `jpg` file is left in `src/` outside `src/public/` (it checks `main` and the commits made by the conversion workflow). 

*Note: "Images in src/public/ stay png: they have fixed URLs that may be linked from outside the docs.*

## Translations

At the moment we do not support translations, see https://github.com/MerginMaps/docs/issues/133

## Static generation (for deployments)

To generate static HTML files, run 

```bash
cd merginmaps/docs
yarn install
yarn build
```

and see the result in `dist` folder

# License

The Mergin Maps product documentation in the `src` are licensed under a [CC-BY license](LICENSE).

All other code in this repository is licensed under a [MIT license](LICENSE-CODE).
