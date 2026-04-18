# SaaS Discovery Platform for Non-AI Tools

A modern web platform for discovering and showcasing SaaS tools that aren't AI-focused. Built with Next.js 14, TypeScript, Tailwind CSS, FastAPI, and PostgreSQL.

## 🎯 Problem Solved

The current tech landscape is saturated with AI tools, making it difficult for innovative non-AI SaaS products to gain visibility. This platform provides dedicated discovery, categorization, and community validation for traditional SaaS tools.

## 🏗️ Architecture

<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 600">
  <!-- Background -->
  <rect width="800" height="600" fill="#f8fafc"/>
  
  <!-- Frontend Layer -->
  <rect x="50" y="40" width="700" height="80" rx="10" fill="#3b82f6" opacity="0.1"/>
  <text x="400" y="85" text-anchor="middle" font-family="Inter" font-size="14" fill="#1e293b" font-weight="600">Frontend Layer (Vercel)</text>
  
  <!-- Next.js Client -->
  <rect x="100" y="60" width="140" height="40" rx="20" fill="#000000"/>
  <text x="170" y="85" text-anchor="middle" font-family="Inter" font-size="12" fill="white" font-weight="500">Next.js 14</text>
  
  <!-- UI Components -->
  <rect x="270" y="60" width="140" height="40" rx="20" fill="#06b6d4"/>
  <text x="340" y="85" text-anchor="middle" font-family="Inter" font-size="12" fill="white" font-weight="500">Tailwind UI</text>
  
  <!-- React Query -->
  <rect x="440" y="60" width="140" height="40" rx="20" fill="#8b5cf6"/>
  <text x="510" y="85" text-anchor="middle" font-family="Inter" font-size="12" fill="white" font-weight="500">React Query</text>
  
  <!-- API Layer -->
  <rect x="50" y="140" width="700" height="80" rx="10" fill="#10b981" opacity="0.1"/>
  <text x="400" y="185" text-anchor="middle" font-family="Inter" font-size="14" fill="#1e293b" font-weight="600">API Layer (Railway)</text>
  
  <!-- FastAPI Backend -->
  <rect x="100" y="160" width="140" height="40" rx="20" fill="#059669"/>
  <text x="170" y="185" text-anchor="middle" font-family="Inter" font-size="12" fill="white" font-weight="500">FastAPI</text>
  
  <!-- PostgreSQL -->
  <rect x="270" y="160" width="140" height="40" rx="20" fill="#059669"/>
  <text x="340" y="185" text-anchor="middle" font-family="Inter" font-size="12" fill="white" font-weight="500">PostgreSQL</text>
  
  <!-- SQLAlchemy ORM -->
  <rect x="440" y="160" width="140" height="40" rx="20" fill="#84cc16"/>
  <text x="510" y="185" text-anchor="middle" font-family="Inter" font-size="12" fill="white" font-weight="500">SQLAlchemy</text>
  
  <!-- Data Layer -->
  <rect x="50" y="240" width="700" height="80" rx="10" fill="#f59e0b" opacity="0.1"/>
  <text x="400" y="285" text-anchor="middle" font-family="Inter" font-size="14" fill="#1e293b" font-weight="600">Data Layer (Railway)</text>
  
  <!-- Tools Table -->
  <rect x="100" y="260" width="100" height="40" rx="20" fill="#d97706"/>
  <text x="150" y="285" text-anchor="middle" font-family="Inter" font-size="12" fill="white" font-weight="500">Tools</text>
  
  <!-- Makers Table -->
  <rect x="230" y="260" width="100" height="40" rx="20" fill="#d97706"/>
  <text x="280" y="285" text-anchor="middle" font-family="Inter" font-size="12" fill="white" font-weight="500">Makers</text>
  
  <!-- Votes Table -->
  <rect x="360" y="260" width="100" height="40" rx="20" fill="#d97706"/>
  <text x="410" y="285" text-anchor="middle" font-family="Inter" font-size="12" fill="white" font-weight="500">Votes</text>
  
  <!-- Categories -->
  <rect x="490" y="260" width="100" height="40" rx="20" fill="#d97706"/>
  <text x="540" y="285" text-anchor="middle" font-family="Inter" font-size="12" fill="white" font-weight="500">Categories</text>
  
  <!-- Infra Layer -->
  <rect x="50" y="340" width="700" height="80" rx="10" fill="#ef4444" opacity="0.1"/>
  <text x="400" y="385" text-anchor="middle" font-family="Inter" font-size="14" fill="#1e293b" font-weight="600">Infrastructure Layer</text>
  
  <!-- Vercel CDN -->
  <rect x="100" y="360" width="140" height="40" rx="20" fill="#dc2626"/>
  <text x="170" y="385" text-anchor="middle" font-family="Inter" font-size="12" fill="white" font-weight="500">Vercel Edge</text>
  
  <!-- Railway Deploy -->
  <rect x="270" y="360" width="140" height="40" rx="20" fill="#dc2626"/>
  <text x="340" y="385" text-anchor="middle" font-family="Inter" font-size="12" fill="white" font-weight="500">Railway CD</text>
  
  <!-- Env Variables -->
  <rect x="440" y="360" width="140" height="40" rx="20" fill="#f97316"/>
  <text x="510" y="385" text-anchor="middle" font-family="Inter" font-size="12" fill="white" font-weight="500">Environment Vars</text>
  
  <!-- Flow Arrows -->
  <line x1="170" y1="100" x2="170" y2="160" stroke="#64748b" stroke-width="2"/>
  <polygon points="165,155 170,165 175,155" fill="#64748b"/>
  
  <line x1="340" y1="100" x2="340" y2="160" stroke="#64748b" stroke-width="2"/>
  <polygon points="335,155 340,165 345,155" fill="#64748b"/>
  
  <line x1="510" y1="100" x2="510" y2="160" stroke="#64748b" stroke-width="2"/>
  <polygon points="505,155 510,165 515,155" fill="#64748b"/>
  
  <line x1="510" y1="200" x2="410" y2="260" stroke="#64748b" stroke-width="2"/>
  <line x1="510" y1="200" x2="280" y2="260" stroke="#64748b" stroke-width="2"/>
  <line x1="510" y1="200" x2="150" y2="260" stroke="#64748b" stroke-width="2"/>
  <line x1="510" y1="200" x2="540" y2="260" stroke="#64748b" stroke-width="2"/>
  
  <!-- Labels -->
  <text x="400" y="460" text-anchor="middle" font-family="Inter" font-size="14" fill="#1e293b" font-weight="600">Auto-deploy with GitHub Actions + Railway</text>
  <text x="400" y="480" text-anchor="middle" font-family="Inter" font-size="12" fill="#64748b">Domain: saas-discovery.vercel.app</text>
  <text x="400" y="500" text-anchor="middle" font-family="Inter" font-size="12" fill="#64748b">API: saas-discovery-api.up.railway.app</text>
</svg>

## ✨ Features

- **Modern Frontend**: Next.js 14 with App Router, TypeScript, and Tailwind CSS
- **Responsive Design**: Mobile-first approach with beautiful UI components
- **Fast API**: Python FastAPI backend with automatic OpenAPI documentation
- **Database**: PostgreSQL with SQLAlchemy ORM for robust data management
- **Real-time**: Instant search and filtering capabilities
- **Voting System**: IP-based upvoting without authentication
- **Categorization**: Smart categorization of non-AI SaaS tools
- **Image Support**: Screenshot storage and display
- **SEO Optimized**: Server-side rendering and meta tags
- **Performance**: Vercel Edge Network and Railway auto-scaling

## 🚀 Quick Start

### Prerequisites
- Node.js 18+ 
- Python 3.9+
- PostgreSQL 14+

### Frontend Setup
```bash
cd frontend
npm install
npm run dev
```

### Backend Setup
```bash
cd api
pip install -r requirements.txt
uvicorn main:app --reload
```

### Environment Variables

**Frontend (.env.local):**
```bash
NEXT_PUBLIC_API_URL=https://saas-discovery-api.up.railway.app
```

**Backend (.env):**
```bash
DATABASE_URL=postgresql://user:password@localhost:5432/saas_discovery
CORS_ORIGINS=https://saas-discovery.vercel.app
```

## 📊 API Documentation

### Base URL
```
https://saas-discovery-api.up.railway.app
```

### Endpoints

#### Tools
```http
GET /api/tools              # List all tools
GET /api/tools/{id}         # Get specific tool
POST /api/tools             # Create new tool
PUT /api/tools/{id}/vote    # Upvote a tool
GET /api/tools/search?q={}  # Search tools
GET /api/tools/category/{category}  # Filter by category
```

#### Makers
```http
GET /api/makers             # List all makers
POST /api/makers            # Create new maker
GET /api/makers/{id}/tools  # Get tools by maker
```

#### Categories
```http
GET /api/categories         # List all categories
```

### Example API Usage

```bash
# Get all tools
curl https://saas-discovery-api.up.railway.app/api/tools

# Create a new tool
curl -X POST https://saas-discovery-api.up.railway.app/api/tools \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Calendly",
    "description": "Scheduling automation software",
    "category": "productivity",
    "url": "https://calendly.com",
    "stack": ["Node.js", "React", "PostgreSQL"]
  }'
```

## 📱 Screenshots

### Desktop View
![Desktop Screenshot](./screenshots/desktop-home.png)

### Mobile View  
![Mobile Screenshot](./screenshots/mobile-home.png)

### Tool Details
![Tool Page](./screenshots/tool-detail.png)

## 🔧 Development

### Local Development
```bash
# Install dependencies
npm install
pip install -r requirements.txt

# Start development servers
npm run dev      # Frontend (http://localhost:3000)
uvicorn main:app --reload  # Backend (http://localhost:8000)

# Run tests
npm test
pytest api/tests/
```

### Deployment

#### Frontend (Vercel)
The frontend automatically deploys to Vercel on every push to main branch.

#### Backend (Railway)
The backend automatically deploys to Railway via GitHub Actions on every push to main branch.

## 🤝 Contributing

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🌟 Roadmap

- [ ] User authentication & profiles
- [ ] Tool collections & lists
- [ ] Advanced filtering & sorting
- [ ] Tool reviews & ratings
- [ ] Email notifications
- [ ] Admin dashboard
- [ ] API rate limiting & caching
- [ ] Mobile app (React Native)
- [ ] Analytics dashboard for makers