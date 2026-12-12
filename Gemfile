source "https://rubygems.org"

# build pelo GitHub Actions (.github/workflows/pages.yml), não mais pelo build legado do Pages
gem "jekyll", "~> 4.4"

group :jekyll_plugins do
  gem "jekyll-paginate"
  gem "jekyll-feed"
  gem "jekyll-sitemap"
  gem "jekyll-seo-tag"
  gem "jekyll-redirect-from"
  gem "jekyll-scholar"
end

# Ruby 3+ não traz webrick, e o jekyll serve precisa dele
gem "webrick"
