/**
 * Team member data — single source of truth for Team TF-141
 * across the HeatShield application.
 *
 * Hierarchy:
 *   1. Bhavin Shankur (SCFU425014) — Team Leader & Project Lead (Backend & Database Management)
 *   2. Furqan Bagwan  (SCFU425004) — Frontend Development
 *   3. Aman Shaikh    (SCFU425013) — EDA & Data Visualization
 */

export const TEAM_META = {
  teamName: 'TF-141',
  projectName: 'HeatShield',
  fullTitle: 'HeatShield — Urban Heat Exposure Analysis & Cooling Intelligence Platform',
  institution: 'MIT Vishwaprayag University (MIT-VPU)',
  domain: 'Solapur, Maharashtra, India',
  projectLeadName: 'Bhavin Shankur',
  projectLeadPrn: 'SCFU425014',
  aboutSentence:
    'HeatShield is developed by Team TF-141, led by Bhavin Shankur, with contributions across frontend development, database engineering, and environmental data analysis.',
};

export const TEAM_SECTION = {
  eyebrow: 'Team TF-141 · Project Leadership & Engineering Roles',
  title: 'The People Behind the Project',
  description: TEAM_META.aboutSentence,
};

export const teamMembers = [
  {
    id: 'bhavin-shankur',
    displayOrder: 1,
    name: 'Bhavin Shankur',
    prn: 'SCFU425014',
    isLead: true,
    position: 'Team Leader & Project Lead',
    badge: 'TEAM LEADER',
    secondaryBadge: 'PROJECT LEAD',
    role: 'Project Lead · Backend & Database Management',
    technicalRole: 'Backend Development & Database Management',
    summary:
      'Leading the development of HeatShield, coordinating project architecture and implementation while overseeing backend engineering, database design, system integration, and technical execution.',
    accentLight: '#0071e3',
    accentDark: '#2997ff',
    contributions: [
      'Project leadership, technical planning, and team coordination across all modules.',
      'Designed the 3NF relational database architecture and Supabase PostgreSQL schema.',
      'Implemented backend logic, Row Level Security policies, and batch ingestion pipelines.',
      'Oversaw end-to-end system integration between database, analytics, and frontend.',
      'Guided technical decision-making and overall project execution.',
    ],
  },
  {
    id: 'furqan-bagwan',
    displayOrder: 2,
    name: 'Furqan Bagwan',
    prn: 'SCFU425004',
    isLead: false,
    position: 'Team Member',
    badge: 'FRONTEND',
    role: 'Frontend Development',
    technicalRole: 'Frontend Development',
    summary:
      'Building the HeatShield web interface, visual design integration, interactive GIS views, and responsive frontend components.',
    accentLight: '#059669',
    accentDark: '#10b981',
    contributions: [
      'Developed the frontend interface of the HeatShield platform.',
      'Worked on user interface implementation and visual design integration.',
      'Built reusable React components, Leaflet GIS views, and responsive layouts.',
      'Contributed to overall user experience, accessibility, and light/dark theming.',
      'Integrated frontend functionality with backend services and analytical views.',
    ],
  },
  {
    id: 'aman-shaikh',
    displayOrder: 3,
    name: 'Aman Shaikh',
    prn: 'SCFU425013',
    isLead: false,
    position: 'Team Member',
    badge: 'EDADV',
    role: 'EDA & Data Visualization',
    technicalRole: 'Exploratory Data Analysis & Data Visualization (EDADV)',
    summary:
      'Conducting data exploration, statistical analysis, visualization, and analytical findings across the Solapur microclimate dataset.',
    accentLight: '#ea580c',
    accentDark: '#f97316',
    contributions: [
      'Performed Exploratory Data Analysis on the HeatShield master dataset.',
      'Executed data exploration, outlier screening, and statistical analysis.',
      'Worked with Python libraries including NumPy, Pandas, and SciPy.',
      'Created data visualizations highlighting temperature and land-cover patterns.',
      'Analysed relationships between LST, NDVI vegetation, and NDBI indices.',
    ],
  },
];
