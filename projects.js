// Edit the profile, experience, education and projects to personalize the website.
const profile={
  "name": "Fatemeh (Aida) Vaziri",
  "initials": "FV",
  "intro": "Architecture graduate & cultural heritage researcher — connecting design, historic places and visitor experience in Rome.",
  "bio": "My background brings together architectural design, cultural heritage research and hands-on visitor coordination across Rome’s historic sites. I explore how spaces, light and stories shape the way people experience places.",
  "skills": "AutoCAD · Revit · 3ds Max · Rhino · Lumion · Adobe Photoshop · Architectural analysis · Spatial and lighting design · Heritage interpretation · Urban storytelling · Tour logistics · Guest relations · Microsoft Office · Digital media",
  "languages": "Persian — Native · English — C1 · Italian — B1",
  "email": "",
  "linkedin": "",
  "cv": ""
};
const experiences=[
  {
    "period": "June 2025 – Present",
    "role": "Tour Coordinator",
    "place": "The Ultimate Italy · Colosseum & Vatican, Rome",
    "details": "Oversee pre-tour preparation, guest check-in and real-time logistics for cultural tours. Resolve visitor inquiries and streamline scheduling across high-traffic heritage landmarks.",
    "tags": "Heritage operations / Visitor experience / Logistics"
  },
  {
    "period": "2024 – 2025",
    "role": "Receptionist",
    "place": "La Reggia dei Principi Hotel · Rome",
    "details": "Managed check-in and check-out, room assignments and guest assistance. Coordinated across hotel departments and followed up on guest reviews on Booking and Expedia.",
    "tags": "Hospitality / Guest relations / Coordination"
  },
  {
    "period": "September – November 2024",
    "role": "Themed City & Night Tour Leader",
    "place": "Rome, Italy",
    "details": "Led three-hour curated walking and social tours exploring lesser-known Roman architectural sites and their historical and macabre legends. Facilitated group dynamics and historical storytelling for international audiences.",
    "tags": "Urban storytelling / Architectural heritage / Group leadership"
  },
  {
    "period": "2018 – 2019",
    "role": "Interior Designer",
    "place": "Relux Architecture Office",
    "details": "Developed interior layouts, furniture configurations and lighting plans. Integrated material selection and architectural drafting within multidisciplinary project teams.",
    "tags": "Interior design / Lighting / Materials / Drafting"
  }
];
const education=[
  {
    "title": "Master of Tourism Strategy and Cultural Heritage",
    "place": "Tor Vergata University, Rome · 2022 – March 2026 · 106/110",
    "details": "Thesis: The Baroque between Wonder and Illusion: Visual Strategies in Rome’s Churches in the Early 18th Century."
  },
  {
    "title": "Bachelor of Architecture",
    "place": "Islamic Azad University, Tehran · 2016 – 2020 · 17.31/20",
    "details": "Architectural design, spatial organization, interior environments and building materials."
  }
];
const projects=[
  {
    "id": "01",
    "title": "Kindergarten Design",
    "category": "Education",
    "description": "Bachelor’s final thesis project integrating spatial storytelling, child-centered zoning and sustainable green architecture.",
    "image": "https://images.unsplash.com/photo-1600607687939-ce8a6c25118c?auto=format&fit=crop&w=1400&q=85",
    "fallback": "assets/residential.svg",
    "alt": "Reference image only; not original project documentation",
    "sample": true,
    "development": "Original drawings and project documentation have not yet been supplied."
  },
  {
    "id": "02",
    "title": "Sustainable Residential Complex",
    "category": "Residential",
    "description": "Green architecture approach emphasizing natural ventilation, daylighting and environmentally responsive materials.",
    "image": "https://images.unsplash.com/photo-1600210492486-724fe5c67fb0?auto=format&fit=crop&w=1400&q=85",
    "fallback": "assets/interior.svg",
    "alt": "Reference image only; not original project documentation",
    "sample": true,
    "development": "Original drawings and project documentation have not yet been supplied."
  },
  {
    "id": "03",
    "title": "Clock & Horology Museum",
    "category": "Cultural architecture",
    "description": "Conceptual design exploring temporal progression, spatial sequence and light modulation.",
    "image": "https://images.unsplash.com/photo-1511818966892-d7d671e672a2?auto=format&fit=crop&w=1400&q=85",
    "fallback": "assets/urban.svg",
    "alt": "Reference image only; not original project documentation",
    "sample": true,
    "development": "Original drawings and project documentation have not yet been supplied."
  },
  {
    "id": "04",
    "title": "General Hospital & Student Dormitory",
    "category": "Functional design",
    "description": "Functional architectural designs focused on efficient circulation, spatial zoning and user comfort.",
    "image": "https://images.unsplash.com/photo-1487958449943-2429e8be8625?auto=format&fit=crop&w=1400&q=85",
    "fallback": "assets/pavilion.svg",
    "alt": "Reference image only; not original project documentation",
    "sample": true,
    "development": "Original drawings and project documentation have not yet been supplied."
  }
];
const experiencePhotos=[
  {
    "url": "https://commons.wikimedia.org/wiki/Special:FilePath/Colosseum%20at%20night.JPG?width=1200",
    "caption": "Colosseum at night — Lukas Bentkamp, public domain",
    "source": "https://commons.wikimedia.org/wiki/File:Colosseum_at_night.JPG"
  },
  {
    "url": "https://images.unsplash.com/photo-1566073771259-6a8506099945?auto=format&fit=crop&w=1200&q=85",
    "caption": "Hospitality atmosphere — illustrative reference",
    "source": "https://unsplash.com"
  },
  {
    "url": "https://images.unsplash.com/photo-1552832230-c0197dd311b5?auto=format&fit=crop&w=1200&q=85",
    "caption": "Rome — illustrative city reference",
    "source": "https://unsplash.com"
  },
  {
    "url": "https://images.unsplash.com/photo-1600210492486-724fe5c67fb0?auto=format&fit=crop&w=1200&q=85",
    "caption": "Interior design — illustrative reference",
    "source": "https://unsplash.com"
  }
];

const drawingCategories=[["concept","Design concept"],["siteAnalysis","Site analysis"],["sitePlans","Site plans"],["diagrams","Architectural diagrams"],["floorPlans","Floor plans"],["elevations","Elevations"],["sections","Sections"],["exterior","Exterior renders"],["interior","Interior renders"]];
