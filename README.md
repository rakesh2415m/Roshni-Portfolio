# Shaik Roshini · Portfolio

"Card-core" portfolio for Shaik Roshini, Visual & Brand Designer (Bangalore): a light, Gen Z card-style site where everything is a card.

- Static site: `index.html` (images and the resume PDF are embedded) plus `sadolin.mp4` (the Sadolin Dulux campaign film)
- Pages from the header: Home, About, Projects, Contact, plus one case-study page per project
  (`#sadolin`, `#belvaa`, `#roaha`, `#sabah`, `#hacker`, `#wcpc`)
- Each case study has the brief, an interactive piece, flip-card design decisions, a drag gallery with a lightbox and a link to the next case
- Contact form is a Netlify form (`contact`); "grab my resume" downloads the PDF

## Run locally

Serve the folder (the film needs a server, not `file://`, in some browsers):

```
python3 -m http.server
```

## Deploy

Works as-is on Netlify (form detection included), Vercel or GitHub Pages.
