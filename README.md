# Architecture portfolio
Warm editorial, responsive static portfolio. Default profile: Fatemeh Vaziri.

## Customize
Edit `projects.js` to change the profile name, initials, biography, skills, contact details and sample projects. Store images and a public-safe CV in `assets/`. Sample projects are fictional.

## Local preview
Run `python -m http.server 8000` and open http://localhost:8000.

## Deployment
In Settings > Pages select GitHub Actions. Run the deployment workflow from Actions if needed. Subsequent pushes to main deploy automatically. Expected URL: https://pmembari.github.io/portfolio/.

## Visual content editor
Open https://pmembari.github.io/portfolio/studio.html. Edit entries, save a local draft, export projects.js and upload it to the repository root. The editor does not authenticate or publish directly. Images can be uploaded to assets through GitHub.

### Project drawing collections
In Portfolio Studio, expand a project and add any number of images under each architectural document category. Use asset paths or public HTTPS URLs. Add captions and alt text. Empty categories are hidden on the public site. Export and publish as before.
