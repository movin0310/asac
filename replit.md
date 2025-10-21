# Church Records Management System
## திருச்சபை பதிவு முறைமை

A comprehensive bilingual (English/Tamil) church records management system for managing baptism and death records across multiple parishes and dioceses.

## Project Overview

This application is designed for church administration to digitally manage and maintain records of baptisms and deaths. It features:
- **Multi-diocese support**: Covers all 18 Tamil Nadu dioceses
- **Role-based access control**: Admin, Data Entry Clerk, and Viewer roles
- **Bilingual interface**: Simultaneous English and Tamil display
- **Tamil keyboard support**: Unicode Tamil text input for names and addresses
- **Certificate generation**: Professional PDF certificates for baptism and death records
- **Advanced reporting**: Monthly summaries, annual statistics, and family reports
- **File uploads**: Support for birth certificates (PDF/JPG/PNG, max 5MB)

## Tech Stack

### Frontend
- **React** with React Router for SPA navigation
- **Vite** for fast development and building
- **Tailwind CSS** for responsive, modern UI
- **react-simple-keyboard** for Tamil virtual keyboard
- **Axios** for API communication
- **jsPDF** for client-side PDF handling
- **date-fns** for date formatting

### Backend
- **Python Flask** REST API
- **Flask-SQLAlchemy** ORM for database operations
- **Flask-Login** for session management
- **PostgreSQL** database (Neon-backed on Replit)
- **ReportLab** for server-side PDF generation
- **Pillow** for image processing

## Project Structure

```
├── client/                 # React frontend
│   ├── src/
│   │   ├── components/    # Reusable components (Layout, TamilKeyboard)
│   │   ├── pages/         # Page components (Login, Dashboard, Forms, Lists, Reports)
│   │   ├── styles/        # Global CSS with Tailwind
│   │   └── App.jsx        # Main app with routing
│   └── package.json
│
├── server/                # Python Flask backend
│   ├── app.py            # Main Flask application with all routes
│   └── pdf_generator.py  # PDF certificate and report generation
│
└── uploads/              # User-uploaded files (birth certificates)
```

## Database Schema

### Users Table
- `id`: Primary key
- `username`: Unique username
- `password_hash`: Hashed password
- `role`: admin | data_entry | viewer
- `created_at`: Timestamp

### Baptism Records Table
- Personal information (child name, DOB, baptism date)
- Family information (father, mother names in English & Tamil)
- Location data (street, parish, village, diocese)
- Church officials (priest, godfather, godmother in English & Tamil)
- Additional data (anbiam name, family name, birth place)
- Contact information (phone, email)
- Documents (birth certificate path, family card number)
- Audit fields (created_by, created_at, updated_at)

### Death Records Table
- Similar structure to baptism records
- Deceased person information
- Death date instead of baptism date
- No godparents fields

## User Roles & Permissions

### Admin
- **Full access**: Create, Read, Update, Delete
- Can delete any record
- Access to all features and reports

### Data Entry Clerk
- **Create & Read**: Can add new records and view existing ones
- Cannot delete records
- Can generate certificates and reports

### Viewer
- **Read-only**: Can only view records
- Can download certificates and reports
- Cannot create, edit, or delete records

## Key Features

### 1. Authentication
- Default admin credentials: `admin` / `admin123`
- Session-based authentication with Flask-Login
- Role-based access control

### 2. Record Management
- **Baptism Records**: Complete form with all required fields
- **Death Records**: Streamlined form for death registrations
- **File Upload**: Birth certificate upload (PDF/JPG/PNG, max 5MB)
- **Validation**: Required field validation and date format checks

### 3. Tamil Support
- **Virtual Keyboard**: On-screen Tamil keyboard for text input
- **Unicode Fonts**: Proper Tamil font rendering (Noto Sans Tamil)
- **Bilingual UI**: All labels shown in both English and Tamil

### 4. Search & Filter
- Search by: name, father/mother name, anbiam name, family name
- Pagination support (20 records per page)
- Real-time search results

### 5. Certificate Generation
- **Bilingual PDFs**: Certificates in English and Tamil
- **Professional Layout**: Clean, formatted certificates
- **Download**: Direct PDF download from record list

### 6. Reports
- **Monthly Baptism Summary**: Baptisms for a specific month/year
- **Annual Parish Statistics**: Yearly stats for a parish
- **Family Records Report**: All records for a family name
- All reports downloadable as PDF

## API Endpoints

### Authentication
- `POST /api/auth/login` - User login
- `POST /api/auth/logout` - User logout
- `GET /api/auth/me` - Get current user

### Baptism Records
- `GET /api/baptism` - List baptism records (with search & pagination)
- `POST /api/baptism` - Create new baptism record
- `GET /api/baptism/<id>` - Get specific record
- `DELETE /api/baptism/<id>` - Delete record (admin only)
- `GET /api/baptism/<id>/certificate` - Download certificate PDF

### Death Records
- `GET /api/death` - List death records
- `POST /api/death` - Create new death record
- `GET /api/death/<id>` - Get specific record
- `DELETE /api/death/<id>` - Delete record (admin only)
- `GET /api/death/<id>/certificate` - Download certificate PDF

### Reports
- `GET /api/reports/monthly-baptism` - Monthly baptism summary PDF
- `GET /api/reports/annual-parish` - Annual parish statistics PDF
- `GET /api/reports/family` - Family records report PDF

### Utilities
- `GET /api/dioceses` - List all Tamil Nadu dioceses
- `GET /uploads/<filename>` - Serve uploaded files

## Environment Variables

Required environment variables (automatically configured on Replit):
- `DATABASE_URL` - PostgreSQL connection string
- `SESSION_SECRET` - Flask session secret key
- `PGHOST`, `PGPORT`, `PGUSER`, `PGPASSWORD`, `PGDATABASE` - PostgreSQL credentials

## Running the Application

### Development
Both workflows run automatically on Replit:
1. **Backend**: `cd server && python app.py` (runs on port 8000)
2. **Frontend**: `cd client && npm run dev` (runs on port 5000)

### First-Time Setup
The database tables are created automatically on first run. The default admin user is created with credentials:
- Username: `admin`
- Password: `admin123`

**⚠️ Change the default admin password after first login for security!**

## Dioceses Covered

The system supports all 18 Tamil Nadu dioceses:
- Chingleput
- Coimbatore
- Dharmapuri
- Dindigul
- Kottar
- Kumbakonam
- Kuzhithurai
- Madras - Mylapore
- Madurai
- Ootacamund
- Palayamkottai
- Pondicherry - Cuddalore
- Salem
- Sivagangai
- Thanjavur
- Tiruchirapalli
- Tuticorin
- Vellore

## Future Enhancements

Potential improvements for future versions:
- Bulk data import from Excel/CSV for historical records
- Advanced certificate customization with diocese-specific logos
- Email notification system for certificate requests
- Dashboard with analytics and visual charts
- User management interface for admins
- Data backup and restore functionality
- Multi-language support (add more languages beyond English/Tamil)
- Mobile-responsive optimizations
- Advanced search filters (date ranges, multiple criteria)
- Audit log for tracking all changes

## Maintenance Notes

### Database Migrations
- The application uses SQLAlchemy ORM
- Schema changes are applied automatically on server restart
- For production, implement proper migration strategy using Alembic

### File Storage
- Uploaded files are stored in the `uploads/` directory
- Consider cloud storage (S3, etc.) for production deployments
- Current limit: 5MB per file

### Security Considerations
- Change default admin password immediately
- Use strong SESSION_SECRET in production
- Implement HTTPS for production deployment
- Regular database backups recommended
- Consider implementing 2FA for admin accounts

## Support & Documentation

For questions or issues:
1. Check this documentation first
2. Review the code comments in key files
3. Check workflow logs for error messages
4. Test with the default admin account first

## License

Built for church administration use. Customize as needed for your diocese.

---

*Last Updated: October 2025*
*Version: 1.0*
