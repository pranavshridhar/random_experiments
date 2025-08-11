FROM debian
RUN apt update && apt install -y g++
COPY random.cpp /lr.cpp
RUN g++ -o test_rand /lr.cpp
CMD ["./test_rand"]
