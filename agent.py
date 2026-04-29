from llm import generate_content
from optimizer import optimize_content
from publisher import publish
from config import PUBLISH_PLATFORMS


class ContentAgent:

    def run(self, topic: str):
        print("🧠 Step1: 生成内容...")
        content = generate_content(topic)

        print("✨ Step2: 优化内容...")
        optimized = optimize_content(content)

        print("🚀 Step3: 发布内容...")
        result = publish(optimized, PUBLISH_PLATFORMS)

        return {
            "original": content,
            "optimized": optimized,
            "publish_result": result
        }
