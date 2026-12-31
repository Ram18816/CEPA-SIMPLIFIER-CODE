# Publish and update the website (GitHub Pages)

The website is **one file: `index.html`**. GitHub Pages shows that file to everyone at
`https://ram18816.github.io/CEPA-SIMPLIFIER/`. You need only a web browser: no software, no command line.

## A. Update the live website (do this after every new version)
1. Unzip `CEPA_Tariff_Assistant_repo.zip` on your computer. The files are at the top level of the zip
   (`index.html`, `docs`, `data`, `build`, …).
   - If your computer saved the new file as `index (1).html` or similar, rename it to exactly **`index.html`** first.
2. Open https://github.com/Ram18816/CEPA-SIMPLIFIER and click **Add file ▸ Upload files**.
3. Drag **only** the new **`index.html`** into the browser window. GitHub replaces the old file of the same name.
4. Leave **Commit directly to the `main` branch** selected and click **Commit changes**.
5. If the repository has a stray copy such as **`index (2).html`**, click it, open the **⋯** menu at the top right,
   choose **Delete file**, then **Commit changes** (again directly to `main`). It does no harm to the site, but it is an
   old version anyone can open.
6. Wait 1–2 minutes, open the website and press **Ctrl+F5** (Mac: **Cmd+Shift+R**) to load the new version. Check:
   - a **Language** drop-down at the top right (not a row of language buttons);
   - typing `rice` in the goods box shows a list of goods;
   - press Enter: the results table has the column **Old Rate (Pre-CEPA)** (on a phone, each result card shows that label);
   - choosing العربية in the drop-down turns the page right-to-left.

## B. Check the Pages setting (once)
**Settings ▸ Pages ▸ Build and deployment**: Source **Deploy from a branch**, Branch **main**, folder **/ (root)**.
Keep it on **/ (root)**: that serves the `index.html` at the top of the repository.
(Choose **/docs** only if you have also uploaded the `docs` folder; then the site serves `docs/index.html`.)

## C. Optional: upload the full source code (for the judges or for a backup)
The website does not need these files, but the code and data make the work checkable.
GitHub's web upload takes **at most 100 files at a time** and **25 MB per file** (the largest file here,
`data/cepa.db`, is about 17 MB). Use `GitHub_Upload_Pack.zip`: it has the files already split into four folders, and
`HOW_TO_UPLOAD.txt` inside it explains each step. On the repository's **main page**, for each folder in order, click
**Add file ▸ Upload files**, drag in **what is inside** the folder (not the folder itself) and click **Commit changes**:
1. `Round_1_main_files`: README, guides, server, `docs`, `pipeline`, `tests`, `presentation` (31 files).
2. `Round_2_data_folder`: the `data` folder (5 files, 19 MB; wait for the upload to finish).
3. `Round_3_build_folder`: the `build` folder (82 files).
4. `Round_4_settings_files`: `.github` (automatic tests), `.devcontainer`, `.gitignore`, `.dockerignore` (4 files).
   Uploading `.github` last means the automatic tests run only when everything is in place.
   On a Mac these names start with a dot and are hidden: press **Cmd+Shift+.** in Finder to see them.

**Privacy tip:** web uploads record your GitHub email address. To keep it private, first turn on
GitHub **Settings ▸ Emails ▸ Keep my email addresses private**.

## D. Starting a new repository from scratch (only if you ever need a second copy)
1. On github.com click **+ ▸ New repository**, give it a name, choose **Public** (Pages is free only for public
   repositories), leave "Add a README" unticked and click **Create repository**.
2. Follow section A (upload `index.html`) and, if you want the code, section C.
3. Follow section B to switch on Pages with **main** and **/ (root)**. The link appears in Settings ▸ Pages after 1–2 minutes.
4. Optional: on the repository page click ⚙ next to **About**, tick **Use your GitHub Pages website**, and save.

## Making a new version yourself
Change the data, code or a language file, run `python build/make_static.py`, and upload the new `index.html` as in section A.
The build writes the same file three times: `index.html` (the website), `docs/index.html` and
`CEPA_Tariff_Assistant.html` (the copy you can double-click or email). The automatic tests check that they are identical.

## If something goes wrong
| Problem | Fix |
|---|---|
| The site still shows the old version | Press Ctrl+F5. Check that the file in the repository is named exactly `index.html` and that its date is today. |
| Pages shows a 404 page | Settings ▸ Pages: folder must be **/ (root)** when `index.html` is at the top level. Wait 2 minutes and refresh. |
| "Too many files" or the upload stops | Upload in the three rounds of section C (each under 100 files). |
| A red cross or "Run failed" email after an upload | The automatic tests ran before all files were uploaded. Upload the rest; the next run turns green. |
| "Pages is not available" | The repository must be **Public** (or you need a paid GitHub plan). |
