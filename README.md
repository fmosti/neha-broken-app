# 🐞 Debugging Exercise: Broken Flask + Redis App

This version contains **intentional bugs** to help you practice debugging Docker and Docker Compose setups.

## 🎯 Your Mission

Run the app using:

```bash
docker-compose up --build
```

Try visiting [http://localhost:5000](http://localhost:5000). You'll notice it doesn't work correctly. Your task is to identify and fix the bugs.

## 🔍 Things to Investigate

1. Why is the app unresponsive or failing?
2. What do the container logs say?
3. Is the Flask app accessible from your browser?
4. Is the Python app able to reach Redis?

## 🧠 Hints

- Check the **Redis hostname** used in the code
- Look at the **Dockerfile steps**
- Make sure ports are correctly **exposed in Compose**
- Use:
  - `docker-compose ps`
  - `docker-compose logs web`
  - `docker exec -it <container> sh`

Good luck — this is real-world stuff! 😄
