from agents import Agent

class MetricsAgent(Agent):
    """
    An agent that collects metrics from Prometheus related to a user question and detects anomalies
    """

    name = "MetricsAgent"
    color = Agent.GREEN

    def __init__(self, prometheus_tool):
        self.prometheus = prometheus_tool

    def run(self,
        service,
        namespace="default",
        duration="15m"):

        self.log(f"Investigating metrics for {service}")

        metrics = self.collect_metrics(
            service,
            namespace,
            duration
        )

        anomalies = self.detect_anomalies(metrics)

        return {
            "metrics": metrics,
            "anomalies": anomalies
        }
    
    def collect_metrics(self, service, namespace, duration):
        """
        Collect metrics from Prometheus for the given service, namespace, and duration
        """
        self.log(f"Collecting metrics for {service} in namespace {namespace} over the last {duration}")

        metrics = {
            "cpu": self.prometheus.cpu_usage(service, namespace, duration),
            "memory": self.prometheus.memory_usage(service, namespace, duration),
            "latency": self.prometheus.p95_latency(service, namespace, duration),
            "errors": self.prometheus.error_rate(service, namespace, duration),
            "restarts": self.prometheus.restarts(service, namespace)
        }

        return metrics
    
    def detect_anomalies(self, metrics):
        """
        Detect anomalies in the collected metrics
        """
        self.log("Detecting anomalies in metrics")

        anomalies = {}

        # Example anomaly detection logic
        if metrics["cpu"] > 80:
            anomalies["cpu"] = "High CPU usage"
        
        if metrics["memory"] > 80:
            anomalies["memory"] = "High memory usage"
        
        if metrics["latency"] > 500:
            anomalies["latency"] = "High latency"
        
        if metrics["errors"] > 5:
            anomalies["errors"] = "High error rate"
        
        if metrics["restarts"] > 3:
            anomalies["restarts"] = "Frequent restarts"

        return anomalies
    