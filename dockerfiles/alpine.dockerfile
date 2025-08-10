FROM alpine
RUN apk add --no-cache g++
COPY linux_random.cpp /lr.cpp
RUN g++ -o test_rand /lr.cpp
CMD ["./test_rand"]
