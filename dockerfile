FROM python:3.11-slim

# Install system dependencies required by PySide6
RUN apt-get update && apt-get install -y \
    libgl1 \
    libx11-xcb1 libxcb1 libxcb-glx0 libxcb-keysyms1 libxcb-image0 \
    libxcb-shm0 libxcb-icccm4 libxcb-sync1 libxcb-render-util0 libxcb-xinerama0 \
    libglib2.0-0 \
    libxrender1 libsm6 libxext6 x11-apps \
    && apt-get clean && rm -rf /var/lib/apt/lists/*

# Set environment variable for Qt
ENV QT_XCB_GL_INTEGRATION=none

# Set working directory
WORKDIR /app

# Copy all project files
COPY . /app

# Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Command to launch your app
CMD ["python", "main.py"]
