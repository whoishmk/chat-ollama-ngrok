.PHONY: install server tunnel run stop

# Install dependencies
install:
	poetry install

# Start Django dev server
server:
	poetry run python manage.py runserver 8000

# Start ngrok tunnel
tunnel:
	ngrok http 8000

# Run both Django server and ngrok (Windows-compatible using start)
# On Windows: use `make run` from cmd or PowerShell
# On Mac/Linux: use `make run` from terminal
ifeq ($(OS),Windows_NT)
run:
	start /B poetry run python manage.py runserver 8000
	@timeout /t 3 >nul
	start ngrok http 8000
else
run:
	poetry run python manage.py runserver 8000 &
	@sleep 2
	ngrok http 8000
endif

# Stop all running processes
ifeq ($(OS),Windows_NT)
stop:
	@taskkill /F /IM python.exe 2>nul || echo No Django server running
	@taskkill /F /IM ngrok.exe 2>nul || echo No ngrok running
else
stop:
	@pkill -f "manage.py runserver" 2>/dev/null || echo "No Django server running"
	@pkill -f ngrok 2>/dev/null || echo "No ngrok running"
endif
