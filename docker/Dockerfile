# Lingkungan build & pengujian yang reproducible untuk robot-tresia
FROM python:3.12-slim

WORKDIR /workspace/robot-tresia

COPY firmware/ ./firmware/

CMD ["python", "-m", "unittest", "discover", "-s", "firmware/tests", "-v"]
