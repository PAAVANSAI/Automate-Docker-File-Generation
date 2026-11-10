```
FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install -r requirements.txt

COPY . .

CMD ["python", "app.py"]
```
This Dockerfile specifies the base image as `python:3.9-slim`, which is a smaller and more lightweight version of the official Python 3.9 image. It then sets the working directory to `/app` and copies the `requirements.txt` file into the container. The `RUN` command is used to install the dependencies specified in the `requirements.txt` file using the `pip` package manager. Finally, the `COPY` command copies the `app.py` file into the container, and the `CMD` command sets the command to run when the container starts.

This Dockerfile assumes that the `app.py` file is located in the same directory as the `Dockerfile`, and that the `requirements.txt` file is located in the same directory as the `app.py` file. If the `requirements.txt` file is located in a different directory, you will need to modify the `COPY` command accordingly.

To use this Dockerfile, you can build the image by running the following command in the terminal:
```
docker build -t my-app .
```
This will build the Docker image and assign the name `my-app` to it. You can then run the container by running the following command:
```
docker run -p 8000:8000 my-app
```
This will start the container and map port 8000 on the host to port 8000 in the container, where the Flask app is listening. You can then access the app in your web browser by navigating to `http://localhost:8000`.