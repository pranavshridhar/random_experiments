FROM ubuntu:22.04
RUN apt update && apt install -y g++
COPY linux_random.cpp /lr.cpp
RUN g++ -o test_rand /lr.cpp
CMD ["./test_rand"]
