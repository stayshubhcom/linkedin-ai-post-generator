from orchestrator.pipeline import Pipeline


def main():

    pipeline = Pipeline()

    result = pipeline.run()

    print("\nGenerated Post\n")


if __name__ == "__main__":
    main()