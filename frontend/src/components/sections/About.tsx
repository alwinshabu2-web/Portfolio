import { motion } from 'framer-motion'
import { useInView } from 'framer-motion'
import { useRef } from 'react'
import { fadeSlideUp, fadeSlideLeft, staggerContainer } from '@/lib/motion'
import { BarChart3, Database, LineChart } from 'lucide-react'

const HIGHLIGHTS = [
  {
    icon: <BarChart3 size={22} />,
    title: 'Data Analysis & Viz',
    desc: 'Extracting actionable insights from complex datasets and presenting them using Python, SQL, and interactive dashboards.',
  },
  {
    icon: <Database size={22} />,
    title: 'Data Pipelines & ETL',
    desc: 'Designing robust data pipelines, cleaning raw data, and optimizing queries in Java, C, and PostgreSQL/SQLite.',
  },
  {
    icon: <LineChart size={22} />,
    title: 'Statistical Modeling',
    desc: 'Applying statistical techniques, regression modeling, and cohort studies to support metrics-driven decision making.',
  },
]

export default function About() {
  const ref = useRef<HTMLDivElement>(null)
  const inView = useInView(ref, { once: true, margin: '-80px' })

  return (
    <section id="about" className="relative z-10 section-padding">
      <div className="section-container">
        <div className="grid lg:grid-cols-2 gap-12 lg:gap-20 items-center">
          {/* Text */}
          <motion.div
            ref={ref}
            initial="hidden"
            animate={inView ? 'visible' : 'hidden'}
            variants={fadeSlideLeft}
          >
            <p className="section-label">About Me</p>
            <h2 className="section-heading mb-6">
              Translating complex datasets into{' '}
              <span className="gradient-text italic">actionable</span> insights.
            </h2>
            <div className="space-y-4 text-[var(--fg-muted)] leading-relaxed text-lg">
              <p>
                I'm a Computer Engineering student specializing in Data Analytics. I love diving into
                messy datasets to uncover hidden trends, tell compelling stories through visualizations,
                and build robust data-handling databases.
              </p>
              <p>
                My technical skill set spans the entire data lifecycle: from clean ingestion and ETL 
                pipelines using Python, Java, and C, to querying relational databases with SQL and 
                visualizing trends in dashboards.
              </p>
              <p>
                I'm looking for opportunities to leverage statistical modeling, data analysis, 
                and ETL design to help teams make confident, data-driven decisions.
              </p>
            </div>
          </motion.div>

          {/* Cards */}
          <motion.div
            initial="hidden"
            animate={inView ? 'visible' : 'hidden'}
            variants={staggerContainer}
            className="grid gap-4"
          >
            {HIGHLIGHTS.map((h) => (
              <motion.div
                key={h.title}
                variants={fadeSlideUp}
                className="glass-hover rounded-xl p-5 flex gap-4 items-start"
              >
                <div className="shrink-0 w-10 h-10 rounded-lg bg-[var(--node)]/10 flex items-center 
                                justify-center text-[var(--node)]">
                  {h.icon}
                </div>
                <div>
                  <h3 className="font-semibold text-[var(--fg)] mb-1">{h.title}</h3>
                  <p className="text-sm text-[var(--fg-muted)] leading-relaxed">{h.desc}</p>
                </div>
              </motion.div>
            ))}
          </motion.div>
        </div>
      </div>
    </section>
  )
}
