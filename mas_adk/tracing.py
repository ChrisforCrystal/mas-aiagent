from opentelemetry import trace
from opentelemetry.sdk.trace import TracerProvider
from opentelemetry.sdk.trace.export import ConsoleSpanExporter, SimpleSpanProcessor
from opentelemetry.sdk.resources import Resource

def setup_default_tracing(service_name: str = "mas-adk-agent"):
    """
    配置 OpenTelemetry 以将 Trace 导出到控制台 (Console)。
    这提供了 "零配置可观测性" (Zero-Config Observability)。
    
    [Go/Rust 笔记] 是的，底层完全使用 opentelemetry 标准库。
    """
    # Create a Resource to identify the service
    # [Go/Rust 笔记] Resource: 标识服务身份。
    # 类似 Go OTel SDK 中的 `resource.New(...)`。
    resource = Resource(attributes={
        "service.name": service_name
    })

    # Create a TracerProvider
    # [Go/Rust 笔记] TracerProvider: Tracer 的工厂。
    # 它是全局的 Trace 管理与配置中心。
    provider = TracerProvider(resource=resource)

    # Create a ConsoleSpanExporter to print spans to stdout
    # [Go/Rust 笔记] Exporter: 负责将 Trace 数据发送到目的地。
    # 这里使用 ConsoleSpanExporter 直接打印到标准输出 (stdout)，方便调试。
    # 生产环境中通常会换成 OTLPSpanExporter 发送到 Jaeger/Tempo。
    exporter = ConsoleSpanExporter()

    # Create a SimpleSpanProcessor to process spans as they are created
    # [Go/Rust 笔记] SpanProcessor: 处理 Span 的管道。
    # SimpleSpanProcessor: 同步处理，生成一个 Span 就导出一次 (适合调试)。
    # BatchSpanProcessor: 批量异步处理 (生产环境推荐)。
    processor = SimpleSpanProcessor(exporter)

    # Add the processor to the provider
    provider.add_span_processor(processor)

    # Sets the global default tracer provider
    # [Go/Rust 笔记] 设置全局 Provider。
    # 类似 `otel.SetTracerProvider(tp)`。
    trace.set_tracer_provider(provider)
    
    print(f"[Tracing] Enabled for service: {service_name}")
