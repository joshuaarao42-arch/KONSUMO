<p align="center">
  <img src="IMAGES/KONSUMO-LOGO.svg" alt="Konsumo logo" width="112" />
  <h1 align="center">Konsumo</h1>
</p>
<p align="center">
  <strong>A household utility monitoring and consumption analytics dashboard</strong>
  <br />
  Track electricity and water usage, understand household consumption patterns, and make more informed decisions about utility costs.
  <br /><br />
  <a href="https://konsumo.vercel.app"><strong>🌐 Live Demo</strong></a>
  ·
  <a href="https://github.com/joshuaarao42-arch/KONSUMO/issues">Report a bug</a>
  ·
  <a href="CONTRIBUTING.md">Contributing</a>
</p>

---

## Overview

**Konsumo** is a Python-based household resource monitoring application focused on electricity and water consumption. It provides a central place to record meter readings, review usage history, estimate costs using configurable tiered tariffs, identify unusual readings, and explore short-term forecasts.

The project combines a lightweight web dashboard, a SQLite database, analytics modules, a JSON API, and a command-line interface. Its web server is built with Python's standard-library `http.server`, keeping the application small and straightforward to run.

| | |
|---|---|
| **Live application** | [https://konsumo.vercel.app](https://konsumo.vercel.app) |
| **Repository** | [joshuaarao42-arch/KONSUMO](https://github.com/joshuaarao42-arch/KONSUMO) |
| **Language** | Python 3.10+ |
| **Database** | PostgreSQL (production) / SQLite (local development) |
| **Interface** | Server-rendered web dashboard and CLI |

## Features

### Household consumption records
- Add electricity and water meter readings with a date, amount, and optional notes.
- Review recorded consumption in the records page.
- Edit and delete existing readings.
- Download the readings that match the current search as a CSV file.
- Store readings locally in SQLite.

### Tariff-based cost estimation
- Calculate estimated costs using configurable tiered rates.
- Use the calculated cost by default or provide a cost override for a reading.
- Change tariff tiers and currency in `konsumo/config.py`.

### Analytics and insights
- Aggregate readings into daily and monthly consumption series.
- Review summary statistics such as total usage, daily average, and peak usage.
- Compare recent monthly consumption.
- View usage charts in the analytics dashboard.

### Unusual-usage detection
- Identify readings that differ significantly from the historical average.
- The current detector uses a z-score threshold of 2.5.
- Review flagged dates, usage amounts, and estimated cost impact.

### Short-term forecasting
- Generate a 30-day usage projection for electricity and water.
- The current forecast combines a recent moving average with a linear trend.
- Forecasting requires at least seven days of recorded daily history.

### Recommendations
- Generate household-saving suggestions using available consumption patterns.

### Konsumo AI assistant
- Open the floating AI assistant from any authenticated dashboard page.
- Ask questions about recent electricity and water readings, recorded costs, and practical ways to save.
- The assistant receives only the signed-in account's latest utility records; it cannot access another account's data.
- AI responses use Google's Gemini 3.5 Flash-Lite free tier. Configure `GEMINI_API_KEY` in Vercel before using the assistant. No Vercel AI Gateway account or paid model configuration is required.

### Account access
- Create an account through the signup page and sign in through the login page. Multiple accounts are supported.
- Accounts use a unique username for both signup and login; email is not required.
- Passwords require at least 12 characters and at least three character types, then are stored as salted PBKDF2-HMAC-SHA256 hashes (600,000 iterations), never as plain text.
- Session tokens are cryptographically random, stored as SHA-256 hashes, and delivered in HTTP-only, SameSite cookies.
- Each account has its own isolated household readings, analytics, forecasts, and recommendations. Users cannot view, edit, or delete another account's records.

## Security

Konsumo includes several baseline protections for its web application:

- Username validation and strong password rules.
- PBKDF2-HMAC-SHA256 password hashing with a per-user random salt.
- Random session tokens stored only as SHA-256 hashes; cookies are HTTP-only and SameSite.
- Same-origin checks for state-changing requests and request markers for JSON API mutations.
- Database-backed rate limits for signup, login, AI requests, and record changes.
- Security headers including Content Security Policy, frame protection, MIME sniffing protection, and referrer policy.
- Account-scoped database queries for household records and AI context.

Existing email-based accounts are migrated to generated usernames based on the previous email prefix and account ID. Their existing passwords remain valid; the first successful login upgrades the stored password hash to the stronger iteration count.

These controls reduce common risks but do not guarantee that any internet-facing application is immune to attacks. Keep dependencies and environment secrets current, and monitor the hosting and database logs.

## Screenshots

<table>
  <tr>
    <td width="33%" align="center">
      <strong>1. Login</strong><br />
      <img src="https://github.com/joshuaarao42-arch/KONSUMO/blob/main/IMAGES/LOGIN.png?raw=true" width="100%" />
    </td>
    <td width="33%" align="center">
      <strong>2. Sign Up</strong><br />
      <img src="https://github.com/joshuaarao42-arch/KONSUMO/blob/main/IMAGES/SIGNUP.png?raw=true" width="100%" />
    </td>
    <td width="33%" align="center">
      <strong>3. Dashboard</strong><br />
      <img src="https://github.com/joshuaarao42-arch/KONSUMO/blob/main/IMAGES/DASHBOARD.png?raw=true" width="100%" />
    </td>
  </tr>
  <tr>
    <td width="33%" align="center">
      <strong>4. Records</strong><br />
      <img src="https://github.com/joshuaarao42-arch/KONSUMO/blob/main/IMAGES/RECORDS.png?raw=true" width="100%" />
    </td>
    <td width="33%" align="center">
      <strong>5. Analytics</strong><br />
      <img src="https://github.com/joshuaarao42-arch/KONSUMO/blob/main/IMAGES/ANALYTICS.png?raw=true" width="100%" />
    </td>
    <td width="33%" align="center">
      <strong>6. Forecast & Insights</strong><br />
      <img src="https://github.com/joshuaarao42-arch/KONSUMO/blob/main/IMAGES/FORECAST.png?raw=true" width="100%" />
    </td>
  </tr>
</table>

## Technology Stack

| Technology | Purpose |
|---|---|
| Python 3.10+ | Application language |
| `http.server` | Lightweight HTTP server and request handling |
| SQLite | Persistent relational data storage |
| pandas | Time-series aggregation and data handling |
| NumPy | Numerical calculations and forecasting |
| Matplotlib | Chart-generation utility |
| HTML and CSS | Dashboard and authentication page presentation |

The browser dashboard is served by the Python application. The project does not require a separate frontend build process.

## Getting Started

### Requirements

- Python 3.10 or newer
- pip
- Git (for cloning the repository)

### 1. Clone the repository

```bash
git clone https://github.com/joshuaarao42-arch/KONSUMO.git
cd KONSUMO
```

### 2. Create and activate a virtual environment

**Windows (PowerShell):**

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

**Windows (Command Prompt):**

```bat
python -m venv .venv
.venv\Scripts\activate.bat
```

**macOS / Linux:**

```bash
python3 -m venv .venv
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install --upgrade pip
pip install -r requirements.txt
pip install pytest
```

### 4. Start the application

```bash
python run.py
```

Open [http://127.0.0.1:5000](http://127.0.0.1:5000) in your browser. Use the signup page to create an account. Each account receives a separate, private household dataset.

### 5. Add demo data (optional)

To populate one account with sample consumption readings, first create an account and find its numeric ID in the `users` table, then run:

```bash
python -m konsumo.cli seed --user-id 1
```

If the web server is already running, refresh the records or dashboard page to view the inserted data.

## Using the Application

1. **Create an account** on the signup page.
2. **Sign in** with the email and password associated with that account.
3. **Add meter readings** for electricity or water, including the reading date and amount.
4. **Review records** to check, edit, or remove saved entries.
5. **Open Analytics** to inspect daily usage charts and summary patterns.
6. **Check Anomalies** to identify unusual consumption readings.
7. **Open Forecast** to view the 30-day projection when enough history is available.
8. **Review Recommendations** for suggestions based on recorded usage.

## Command-Line Interface

Konsumo includes a small CLI for database setup and starting the web server.

Seed the database with sample readings:

```bash
python -m konsumo.cli seed
```

Start the web server through the CLI:

```bash
python -m konsumo.cli serve
```

The seed command requires `--user-id` to ensure sample records belong to a specific account. The CLI also accepts options:

```bash
python -m konsumo.cli serve --host 127.0.0.1 --port 5000
python -m konsumo.cli serve --db ./data/konsumo.sqlite3
```

You can also launch the application using `python run.py`, which reads the `PORT` environment variable when available (useful for hosting platforms).

## JSON API

The application exposes JSON endpoints for consumption data and cost estimates. These endpoints are protected by the same login/session requirement as the dashboard.

| Endpoint | Method | Description |
|---|---|---|
| `/api/daily/<resource>` | GET | Daily usage series; supports optional `?start=YYYY-MM-DD` |
| `/api/monthly/<resource>` | GET | Monthly usage and cost summary |
| `/api/forecast/<resource>` | GET | Forecast points, recent history, and forecast metrics |
| `/api/stats/<resource>` | GET | Summary statistics for a resource |
| `/api/quote` | POST | Estimate tariff cost from a resource and amount |
| `/api/seed` | POST | Add sample readings to the database |

The supported resource values are `electricity` and `water`.

Example request for a tariff quote:

```bash
curl -X POST http://127.0.0.1:5000/api/quote \
  -H "Content-Type: application/json" \
  -H "Origin: http://127.0.0.1:5000" \
  -H "X-KONSUMO-Request: 1" \
  -d '{"resource":"electricity","amount":120}'
```

For authenticated API requests, send a valid session cookie obtained after signing in.

## Configuration

Application defaults are defined in `konsumo/config.py`.

- **Database path:** `DEFAULT_DB_PATH` (defaults to `konsumo.sqlite3` in the project root).
- **Currency:** `CURRENCY` (currently `PHP`).
- **Tariff tiers:** `TARIFFS` (separate tier definitions for electricity and water).

The default tariff values are example configuration values. Review and replace them with the rates applicable to your utility provider before relying on cost estimates.

## Project Structure

```text
KONSUMO/
├── konsumo/
│   ├── __init__.py
│   ├── analytics.py          # Usage aggregation, cost calculation, anomaly detection
│   ├── cli.py                # Command-line entry point
│   ├── config.py             # Database path, currency, and tariff settings
│   ├── database.py           # SQLite schema and database connections
│   ├── forecasting.py        # 30-day usage forecasting
│   ├── recommendations.py    # Consumption-based recommendations
│   ├── repository.py         # Consumption record data operations
│   ├── seed.py               # Sample data generation
│   └── web/
│       ├── app.py             # HTTP routes, pages, and JSON API
│       ├── auth.py            # Account authentication and sessions
│       └── views.py           # HTML templates and styling
├── scripts/
│   └── generate_charts.py     # Static chart-generation utility
├── patches/                   # Development patch/reference files
├── requirements.txt
├── run.py                     # Main application launcher
├── CONTRIBUTING.md
├── LICENSE
└── README.md
```

## Deployment

The live application is deployed on [Vercel](https://vercel.com/):

**[https://konsumo.vercel.app](https://konsumo.vercel.app)**

The repository uses the Vercel Python Function entry point in `api/index.py`. The existing server-rendered dashboard, authentication pages, records, analytics, forecasting, recommendations, and JSON routes are served through that entry point.

Production uses PostgreSQL through the `DATABASE_URL` environment variable. The database is hosted on [Neon](https://neon.tech/) and uses a pooled connection string for serverless requests. Keep database credentials private and never commit them to Git. SQLite remains available for local development.

**Existing data:** Vercel does not automatically import data from an older Render SQLite database. Any accounts or records that need to be retained must be exported and migrated separately.

For local development, leave `DATABASE_URL` unset to use the local SQLite database. To test PostgreSQL locally, set `DATABASE_URL` to a development database connection string before running `python run.py`.

## Development and Contribution

Contributions, bug reports, and improvement suggestions are welcome. Before submitting a change:

1. Read [CONTRIBUTING.md](CONTRIBUTING.md).
2. Create a focused feature or fix branch.
3. Keep business logic separate from the web presentation layer.
4. Include or update tests when changing application behavior.
5. Include screenshots when changing the user interface.
6. Open a pull request describing the change.

Automated regression tests cover username authentication, password hashing and validation, session handling, legacy-account migration, account-level record isolation, and the Vercel signup/login flow. GitHub Actions runs Python compilation and the test suite on pushes and pull requests.

## Current Limitations

- Only electricity and water resources are supported.
- Each registered account has a separate household workspace; there is no shared-household invitation feature yet.
- There is no password-reset workflow. Account access uses usernames and passwords; email verification is not required.
- Forecast quality depends on the amount and consistency of recorded history.
- Cost estimates depend on the tariff configuration and may not match a provider's complete bill, taxes, fees, or adjustments.
- Persistent storage must be configured on the hosting platform to retain production data.

## Roadmap

Potential future improvements include:

- CSV import and export for meter readings.
- Multiple households, users, and meters with data isolation.
- Budget limits and consumption alerts.
- Additional resources such as gas.
- Expanded automated tests and reporting.
- More detailed tariff configuration and bill breakdowns.

## Author

**Joshua Arao**  
Computer Science Student  
University of Science and Technology of Southern Philippines

## License

This project is distributed under the [MIT License](LICENSE).
