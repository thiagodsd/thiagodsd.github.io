# Bloco de código com linhas numeradas, uma linha da tabela por linha de código:
# o número fica alinhado mesmo quando a linha quebra no celular (o gutter do HTMLTable não acompanha).
# O kramdown instancia o formatter com um só argumento (opts), e o HTMLLineTable pede dois.
require "rouge"

module Rouge
  module Formatters
    class HTMLLinhas < HTMLLineTable
      def initialize(opts = {})
        super(HTML.new, opts)
      end

      # .highlight é o escopo das cores em syntax.css; o id "line-N" repetiria em cada bloco da página
      def stream(tokens)
        super { |html| yield %(<div class="highlight">#{html.gsub(/ id="line-\d+"/, '')}</div>) }
      end
    end
  end
end
