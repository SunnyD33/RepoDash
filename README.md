# RepoDash

[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](https://opensource.org/licenses/MIT)

A powerful, interactive dashboard that visualizes GitHub repository statistics and development patterns. This tool provides insights into code activity, contributor dynamics, and language distributions to help developers better understand their projects.

![Dashboard Preview](https://via.placeholder.com/800x450?text=GitHub+Analytics+Dashboard)

## 🚀 Features

- **Repository Activity Visualization**: Track commit patterns, code changes, and development velocity
- **Contributor Analysis**: Identify key contributors and collaboration patterns
- **Language Distribution**: Visualize programming language breakdown across repositories
- **Pull Request Statistics**: Analyze PR approval times and review patterns
- **Customizable Time Range**: Focus on specific development periods
- **Responsive Design**: Works seamlessly across desktop and mobile devices
- **Local Caching**: Respects GitHub's API rate limits

## 💻 Tech Stack

### Backend
- [FastAPI](https://fastapi.tiangolo.com/) - High-performance API framework
- [PyGithub](https://github.com/PyGithub/PyGithub) - GitHub API wrapper for Python
- [Pandas](https://pandas.pydata.org/) - Data processing and analysis

### Frontend
- [React](https://reactjs.org/) - UI component library
- [Chart.js](https://www.chartjs.org/) - Interactive data visualizations
- [D3.js](https://d3js.org/) - Advanced visualization capabilities

## 🔧 Installation

### Prerequisites
- Python 3.8+
- Node.js 14+
- GitHub Personal Access Token ([How to create one](https://docs.github.com/en/authentication/keeping-your-account-and-data-secure/creating-a-personal-access-token))

### Backend Setup

```bash
# Clone the repository
git clone https://github.com/yourusername/github-analytics-dashboard.git
cd github-analytics-dashboard/backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Set up environment variables
echo "GITHUB_TOKEN=your_github_token" > .env

# Run the backend server
uvicorn app.main:app --reload
```

### Frontend Setup

```bash
# Navigate to frontend directory
cd ../frontend

# Install dependencies
npm install

# Start development server
npm start
```

The application will be available at `http://localhost:3000`

## 📊 Usage

1. **Enter a Repository**: Type the owner and repository name (e.g., `facebook/react`)
2. **Explore Visualizations**: Navigate between different analytics views
3. **Adjust Time Periods**: Use the date range selector to focus on specific time periods
4. **Export Data**: Download visualization data in CSV format for further analysis

## 🖼️ Screenshots

<table>
  <tr>
    <td><img src="https://via.placeholder.com/400x225?text=Commit+Activity" alt="Commit Activity" /></td>
    <td><img src="https://via.placeholder.com/400x225?text=Language+Distribution" alt="Language Distribution" /></td>
  </tr>
  <tr>
    <td><img src="https://via.placeholder.com/400x225?text=Contributor+Network" alt="Contributor Network" /></td>
    <td><img src="https://via.placeholder.com/400x225?text=Pull+Request+Analytics" alt="PR Analytics" /></td>
  </tr>
</table>

## 🛠️ API Documentation

The backend provides the following API endpoints:

- `GET /api/repo/{owner}/{repo}` - Basic repository information
- `GET /api/repo/{owner}/{repo}/commits` - Commit activity statistics
- `GET /api/repo/{owner}/{repo}/languages` - Language distribution
- `GET /api/repo/{owner}/{repo}/contributors` - Contributor statistics
- `GET /api/repo/{owner}/{repo}/pulls` - Pull request analytics

For detailed API documentation, visit `http://localhost:8000/docs` when the backend server is running.

## 🧪 Testing

### Backend Tests

```bash
cd backend
pytest
```

### Frontend Tests

```bash
cd frontend
npm test
```

## 📝 Design Decisions

- **Caching Strategy**: The application implements file-based caching to minimize GitHub API calls and avoid rate limiting issues. Cache entries expire after one hour to balance freshness and performance.

- **Data Processing Architecture**: Raw GitHub API data is transformed through a dedicated statistics processor, converting API responses into visualization-ready formats optimized for frontend rendering.

- **Modular Visualization Components**: Each chart is implemented as a standalone component with its own data fetching and processing logic, allowing for independent development and testing.

## 🔜 Roadmap

- [ ] Add support for organization-level analytics
- [ ] Implement commit code change heatmap
- [ ] Add code quality metrics integration
- [ ] Create comparative analytics between repositories
- [ ] Add user authentication for private repositories
- [ ] Implement data export in multiple formats

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add some amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 👏 Acknowledgements

- [GitHub REST API](https://docs.github.com/en/rest) for providing the data
- [FastAPI](https://fastapi.tiangolo.com/) for the efficient API framework
- [React](https://reactjs.org/) for the frontend library
- [Chart.js](https://www.chartjs.org/) and [D3.js](https://d3js.org/) for visualization capabilities

---

Developed by [Your Name](https://yourwebsite.com) - [@yourusername](https://github.com/yourusername)
