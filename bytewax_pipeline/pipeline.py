from bytewax.dataflow import Dataflow
from bytewax.connectors.stdio import StdOutSink

flow = Dataflow("financial-news")

# For now, this is just a basic pipeline.
# We'll replace the input with NewsAPI in the next step.

flow.output("output", StdOutSink())