# AgroScope 🌱

**Turn Crop Waste into Revenue**

AgroScope is an AI-powered platform designed to bridge the gap between farmers and industrial buyers. We help farmers turn agricultural waste (like stubble) into a valuable commodity, connecting them with bioenergy companies and paper manufacturers who need raw materials.

![AgroScope Dashboard](https://images.unsplash.com/photo-1625246333195-551e50519cfd?q=80&w=2000&auto=format&fit=crop) 
*(Note: Screenshot placeholder - add your actual dashboard screenshot here)*

---

## 🚀 Key Features

*   **Smart Matchmaking**: Uses ML to pair farmers with the best local buyers based on crop type, volume, and logistics.
*   **Price Discovery**: Provides real-time market estimates for different types of crop residue.
*   **Logistics Optimization**: Helps plan collection routes to minimize transportation costs.
*   **Sustainability Tracking**: Monitors carbon offset potential by preventing stubble burning.

## 🛠️ Tech Stack

*   **Frontend**: React, TypeScript, Vite, TailwindCSS
*   **UI Components**: shadcn/ui
*   **Backend & Data**: Python (Data Processing), Pandas, Scikit-Learn

## 📦 Getting Started

### Prerequisites

*   Node.js (v18+)
*   Python (v3.8+)

### 1. Installation

```bash
# Clone the repo
git clone https://github.com/adithya916/AgroScope.git
cd AgroScope

# Install frontend dependencies
npm install
```

### 2. Setup Data Environment

For privacy and security reasons, the real datasets (farmer info, company contracts) and trained ML models are **not** included in this repository.

To run the application locally, you can generate synthetic test data using the provided script:

```bash
# Install python requirements (if needed)
pip install pandas numpy

# Generate mock data and models
python generate_mock_data.py
```

This will create dummy CSVs (`farmers_dataset.csv`, etc.) and mock `.pkl` model files so the application logic runs smoothly.

### 3. Run the App

```bash
npm run dev
```

Open `http://localhost:5173` in your browser.

## 🤝 Contributing

We welcome contributions! Please feel free to check the [issues page](https://github.com/adithya916/AgroScope/issues) if you want to contribute.

1.  Fork the Project
2.  Create your Feature Branch (`git checkout -b feature/AmazingFeature`)
3.  Commit your Changes (`git commit -m 'Add some AmazingFeature'`)
4.  Push to the Branch (`git push origin feature/AmazingFeature`)
5.  Open a Pull Request

## 📄 License

This project is licensed under the MIT License.
