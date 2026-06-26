from app.models.pipeline import Pipeline

pipelines = {
    "ecommerce": Pipeline(name="ecommerce", width=1000, height=1000, quality=90),
    "blog": Pipeline(name="blog", width=800, height=600, quality=80),
    "profile": Pipeline(name="profile", width=300, height=300, quality=70),
}

def get_pipeline(name: str):
    return pipelines.get(name)
