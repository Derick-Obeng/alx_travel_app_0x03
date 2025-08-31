# ALX Travel App 0x03

A Django REST API application for travel bookings with Celery background task processing and email notifications.

## Features

- Travel listing management
- Booking system with email confirmations
- Payment processing with Chapa integration
- Background email notifications using Celery and RabbitMQ
- Asynchronous task processing

## Prerequisites

- Python 3.8+
- MySQL
- RabbitMQ (for Celery message broker)

## Installation

1. **Clone the repository:**
   ```bash
   git clone <your-repo-url>
   cd alx_travel_app_0x03
   ```

2. **Create and activate virtual environment:**
   ```bash
   python -m venv .venv
   # On Windows:
   .venv\Scripts\activate
   # On macOS/Linux:
   source .venv/bin/activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r alx_travel_app/requirement.txt
   ```

4. **Set up environment variables:**
   ```bash
   cp .env.example .env
   # Edit .env file with your actual values
   ```

5. **Install and start RabbitMQ:**
   
   **On Windows:**
   - Download and install RabbitMQ from https://www.rabbitmq.com/download.html
   - Start RabbitMQ service
   
   **On macOS:**
   ```bash
   brew install rabbitmq
   brew services start rabbitmq
   ```
   
   **On Ubuntu/Linux:**
   ```bash
   sudo apt-get install rabbitmq-server
   sudo systemctl start rabbitmq-server
   sudo systemctl enable rabbitmq-server
   ```

6. **Set up MySQL database:**
   ```bash
   # Create database in MySQL
   mysql -u root -p
   CREATE DATABASE travel_app_db;
   ```

7. **Run database migrations:**
   ```bash
   python manage.py makemigrations
   python manage.py migrate
   ```

## Running the Application

1. **Start the Django development server:**
   ```bash
   python manage.py runserver
   ```

2. **Start Celery worker (in a new terminal):**
   ```bash
   # Navigate to project directory and activate virtual environment
   cd alx_travel_app_0x03
   .venv\Scripts\activate  # On Windows
   
   # Start Celery worker
   celery -A alx_travel_app worker --loglevel=info
   ```

3. **Optional: Start Celery monitor (in another terminal):**
   ```bash
   celery -A alx_travel_app flower
   ```

## API Endpoints

- `GET /api/listings/` - List all travel listings
- `POST /api/listings/` - Create a new listing
- `GET /api/bookings/` - List all bookings
- `POST /api/bookings/` - Create a new booking (triggers email)
- `POST /api/initiate-payment/<booking_id>/` - Initiate payment
- `GET /api/verify-payment/<tx_ref>/` - Verify payment (triggers email)

## Testing Background Tasks

1. **Create a booking:**
   ```bash
   curl -X POST http://localhost:8000/api/bookings/ \
   -H "Content-Type: application/json" \
   -d '{
     "listing": 1,
     "guest_name": "John Doe",
     "guest_email": "john@example.com",
     "start_date": "2024-01-15",
     "end_date": "2024-01-20"
   }'
   ```

2. **Check Celery worker logs** to see the email task being processed.

3. **Check console output** for the email content (when using console email backend).

## Configuration

### Email Settings

The application supports multiple email backends:

- **Console Backend (Development):** Prints emails to console
- **SMTP Backend (Production):** Sends actual emails

Configure in `.env`:
```env
# For development (prints to console)
EMAIL_BACKEND=django.core.mail.backends.console.EmailBackend

# For production (sends actual emails)
EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=your-email@gmail.com
EMAIL_HOST_PASSWORD=your-app-password
```

### Celery Settings

Configure Celery broker and result backend in `.env`:
```env
CELERY_BROKER_URL=amqp://guest:guest@localhost:5672//
CELERY_RESULT_BACKEND=rpc://
```

## Background Tasks

The application includes the following Celery tasks:

1. **Booking Confirmation Email:** Sent when a new booking is created
2. **Payment Confirmation Email:** Sent when a payment is successfully verified

## Troubleshooting

1. **RabbitMQ Connection Issues:**
   - Ensure RabbitMQ is running: `sudo systemctl status rabbitmq-server`
   - Check connection URL in `.env`

2. **Email Not Sending:**
   - Check email configuration in `.env`
   - Verify Celery worker is running
   - Check Celery worker logs for errors

3. **Database Issues:**
   - Ensure MySQL is running
   - Check database credentials in `.env`
   - Run migrations: `python manage.py migrate`

## Development

To add new background tasks:

1. Define the task in `listings/tasks.py` using `@shared_task` decorator
2. Import and call the task with `.delay()` method where needed
3. Test the task by monitoring Celery worker logs

## License

This project is licensed under the MIT License.