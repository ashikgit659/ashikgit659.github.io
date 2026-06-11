import os
import django

# Set up Django environment
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'ashik_dev.settings')
django.setup()

from portal.models import Product, Service, BlogPost, ContactLead

def seed_data():
    print("Clearing old database records...")
    Product.objects.all().delete()
    Service.objects.all().delete()
    BlogPost.objects.all().delete()
    ContactLead.objects.all().delete()
    
    print("Seeding personalized portfolio data for Ashikur Rahman...")

    # 1. Products (Real projects from Ashik's portfolio)
    products = [
        {
            "title": "Noor",
            "slug": "noor",
            "icon_class": "fas fa-mosque",
            "summary": "A beautiful, modern Islamic web application built with Next.js featuring a Quran reader, prayer times, duas, and qibla compass.",
            "description": "Noor is a thoughtfully designed Islamic web application built with Next.js. It features a complete Quran reader, prayer time calculations, custom tasbeeh counters, qibla direction finding, and a collection of daily duas. Designed to serve as a distraction-free and responsive workspace for daily spiritual tracking."
        },
        {
            "title": "ScreenCap-Studio",
            "slug": "screencap-studio",
            "icon_class": "fas fa-video",
            "summary": "A powerful Google Chrome extension for screen recording and capturing screenshots with quality presets and PiP webcam overlays.",
            "description": "ScreenCap-Studio is a modern Chrome extension built for screen recording and screenshot captures. Supports customizable quality presets, local microphone/tab audio mixing, picture-in-picture webcam overlays, and a built-in media management dashboard to preview and manage recordings."
        },
        {
            "title": "Education Platform & Portal Apps",
            "slug": "education-platform-portal",
            "icon_class": "fas fa-graduation-cap",
            "summary": "Enterprise student and faculty portal platforms maintained with Next.js, Angular, and PrimeNG at Daffodil Software.",
            "description": "A set of component-driven web applications and dashboards developed for Daffodil Software Limited. Handles class enrollment modules, university schedules, academic records, and interactive reporting panels. Highly optimized with PrimeNG components and Tailwind styling."
        },
        {
            "title": "Plant Disease Early Detection",
            "slug": "plant-disease-detection",
            "icon_class": "fas fa-leaf",
            "summary": "BSc thesis project using Convolutional Neural Networks (CNNs) to detect plant leaf illnesses from real image datasets.",
            "description": "An AI-powered computer vision project trained to detect early symptoms of plant leaf diseases. Built utilizing Python, TensorFlow/Keras, and OpenCV. Compares various CNN models to optimize training accuracy and deploy lightweight models suited for agricultural apps."
        },
        {
            "title": "PlayStream",
            "slug": "playstream",
            "icon_class": "fas fa-play",
            "summary": "A low-latency real-time screen-sharing and media streaming platform with Socket.io chat.",
            "description": "PlayStream is a real-time web application built with JavaScript, WebRTC, and Socket.io. Allows multiple users to watch streams and video sharing synchronously with low latency. Features an integrated live messaging channel for real-time interactions."
        },
        {
            "title": "Table_Gen",
            "slug": "table-gen",
            "icon_class": "fas fa-table",
            "summary": "A dynamic frontend data table generator with export options to CSV, JSON, and raw HTML formats.",
            "description": "Table_Gen is an interactive developer tool that simplifies data grid creation. Allows users to dynamic-generate tables, configure cells, style columns, and export data directly into CSV or HTML tables ready for reports."
        }
    ]

    for p in products:
        Product.objects.get_or_create(slug=p["slug"], defaults=p)

    # 2. Services (Based on Ashik's areas of expertise)
    services = [
        {
            "title": "Frontend Engineering",
            "slug": "frontend-engineering",
            "icon_class": "fas fa-code",
            "summary": "Building responsive, portal-based web apps and education platforms with component-driven frameworks.",
            "description": "Development of interactive and fast-loading web applications. Highly experienced in building modular structures with Next.js, Angular, and React. Backed by responsive CSS, grid design patterns, and state-of-the-art libraries like PrimeNG."
        },
        {
            "title": "API Integration & Workflows",
            "slug": "api-integration",
            "icon_class": "fas fa-link",
            "summary": "Collaborating with backend developers for smooth endpoint integration and application workflow validation.",
            "description": "Connecting user interfaces with database engines through structured REST APIs. Utilizing testing environments like Postman and documentation tools like Swagger to test, debug, and connect payloads efficiently."
        },
        {
            "title": "Machine Learning & CV",
            "slug": "machine-learning-cv",
            "icon_class": "fas fa-brain",
            "summary": "Building and training CNN models for image processing, computer vision tasks, and dataset optimization.",
            "description": "Engineering data pipelines for computer vision model evaluation. Trained and deployed Convolutional Neural Networks (CNNs) for image detection tasks, integrating Python libraries like TensorFlow, OpenCV, and PyTorch."
        },
        {
            "title": "Data Analysis & Scripting",
            "slug": "data-analysis",
            "icon_class": "fas fa-chart-line",
            "summary": "Exploratory analysis, data cleaning, custom graphs, and automated script workflows.",
            "description": "Analyzing complex datasets to extract patterns. Experienced in data wrangling, data processing pipelines, and visualizations using Python, Pandas, NumPy, and Matplotlib."
        }
    ]

    for s in services:
        Service.objects.get_or_create(slug=s["slug"], defaults=s)

    # 3. Blog Articles (Personal developer notes and learning logs)
    blogs = [
        {
            "title": "Solving Low-Latency Screen Sharing with WebRTC and Socket.io",
            "slug": "webrtc-screen-sharing",
            "summary": "A deep dive into WebRTC connection handshakes, ICE candidates, and WebSocket signaling for smooth screen broadcasting.",
            "content": "Building PlayStream taught me a lot about the complexities of peer-to-peer streaming in web browsers. While WebSockets are great for text chat, streaming video frames requires low-overhead protocols. WebRTC uses UDP pathways to send media streams directly between peers, but setting this up requires a signaling server to negotiate network addresses. By using Socket.io, we orchestrate the initial SDP offer/answer exchange and ICE candidate handshakes, letting peers connect directly and stream with less than 200ms latency.",
            "read_time": 6
        },
        {
            "title": "Classifying Plant Diseases: A Developer's Journey into CNN Architectures",
            "slug": "plant-disease-classification-cnn",
            "summary": "How I trained Convolutional Neural Networks on custom leaf imagery datasets and evaluated their accuracies.",
            "content": "For my BSc thesis, I focused on early detection of crop diseases, which is a major issue in agriculture. Using TensorFlow, Keras, and OpenCV, I processed thousands of leaf images. The journey involved tuning hyper-parameters, adjusting convolution layers, applying dropout to prevent overfitting, and testing different learning rates. Comparing models like ResNet versus simpler custom sequential CNN structures helped identify the sweet spot where accuracy is high but resource usage remains light enough to run on budget-friendly edge devices.",
            "read_time": 5
        }
    ]

    for b in blogs:
        BlogPost.objects.get_or_create(slug=b["slug"], defaults=b)

    # 4. Mock Contact Leads (Appropriate demo dummy data for testing)
    leads = [
        {
            "name": "Jane Smith",
            "email": "janesmith@innovatelabs.com",
            "phone": "+1-555-0182",
            "subject": "Next.js Dashboard Integration",
            "message": "Hi Ashikur, we are looking for a frontend developer to rebuild our partner portal into Next.js. We have the REST APIs ready and need an expert to integrate them with dynamic, responsive grids. Let us know your availability."
        },
        {
            "name": "Prof. Harun Ur Rashid",
            "email": "harun.rashid@diu.edu.bd",
            "phone": "+8801711223344",
            "subject": "Research Collaboration in Plant Pathology",
            "message": "Dear Ashikur, I read your thesis summary on early plant disease detection. We have a new image dataset of tea leaf anomalies and would like to collaborate on modifying your CNN architecture to classify these. Let me know if you are interested."
        }
    ]

    for l in leads:
        ContactLead.objects.get_or_create(email=l["email"], defaults=l)

    print("Ashik's developer database seeding completed successfully!")

if __name__ == '__main__':
    seed_data()
