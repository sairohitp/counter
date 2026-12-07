.PHONY: serve test docker

serve:
	./scripts/serve.sh

test:
	cd cli && python3 -m unittest -v

docker:
	docker build -t tally-counter . && docker run --rm -p 8080:80 tally-counter
